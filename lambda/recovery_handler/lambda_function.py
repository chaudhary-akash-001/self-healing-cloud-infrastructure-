import json
import logging
import os
import sys
from pathlib import Path
from datetime import datetime, timezone

import boto3
from botocore.exceptions import ClientError

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.recovery.auto_recovery import recover_server

logger = logging.getLogger()
logger.setLevel(logging.INFO)

AWS_REGION = os.environ.get("AWS_REGION", "ap-southeast-2")

INSTANCE_ID = os.environ.get(
    "RECOVERY_INSTANCE_ID",
    "i-09c0d02b099860a5e"
)

EXPECTED_ALARM = "self-healing-high-cpu-alarm"

# Safety switch: actual reboot remains disabled.
ENABLE_AUTO_REBOOT = (
    os.environ.get("ENABLE_AUTO_REBOOT", "false").lower() == "true"
)

ec2 = boto3.client("ec2", region_name=AWS_REGION)


def log_recovery_record(context, alarm_name, state,
                        decision, recovery_status):

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": "RECOVERY_RECORD",
        "request_id": context.aws_request_id,
        "alarm_name": alarm_name,
        "alarm_state": state,
        "instance_id": INSTANCE_ID,
        "recovery_decision": decision,
        "recovery_status": recovery_status,
        "auto_reboot_enabled": ENABLE_AUTO_REBOOT
    }

    print(json.dumps(record))


def check_reboot_permission():

    try:
        ec2.reboot_instances(
            InstanceIds=[INSTANCE_ID],
            DryRun=True
        )

    except ClientError as error:

        code = error.response["Error"]["Code"]

        if code == "DryRunOperation":
            logger.info("EC2 reboot permission verified.")
            return True

        logger.error("EC2 permission check failed: %s", code)
        return False

    return False


def lambda_handler(event, context):

    logger.info("Received SNS alarm notification")

    results = []

    for record in event.get("Records", []):

        message = record.get("Sns", {}).get("Message", "{}")

        try:
            alarm_data = json.loads(message)

        except json.JSONDecodeError:
            logger.warning("Invalid JSON alarm message")
            continue

        alarm_name = alarm_data.get("AlarmName", "Unknown")
        state = alarm_data.get("NewStateValue", "UNKNOWN")
        reason = alarm_data.get("NewStateReason", "")

        logger.info("Alarm: %s", alarm_name)
        logger.info("State: %s", state)
        logger.info("Reason: %s", reason)

        if alarm_name != EXPECTED_ALARM or state != "ALARM":
            logger.info("Alarm does not qualify for recovery.")
            continue

        decision = recover_server(
            "WARNING",
            [reason] if reason else ["High CPU detected"]
        )

        recovery_status = "RECOMMENDED"

        if decision == "RECOVERY_RECOMMENDED":

            permission_ok = check_reboot_permission()

            if not permission_ok:
                recovery_status = "PERMISSION_CHECK_FAILED"

            elif ENABLE_AUTO_REBOOT:

                try:
                    ec2.reboot_instances(
                        InstanceIds=[INSTANCE_ID]
                    )

                    logger.warning(
                        "EC2 reboot requested for %s",
                        INSTANCE_ID
                    )

                    recovery_status = "REBOOT_REQUESTED"

                except ClientError:
                    logger.exception("EC2 reboot request failed")
                    recovery_status = "REBOOT_REQUEST_FAILED"

            else:
                logger.info(
                    "Dry-run mode: actual EC2 reboot disabled."
                )

        logger.info("Recovery status: %s", recovery_status)

        log_recovery_record(
            context,
            alarm_name,
            state,
            decision,
            recovery_status
        )

        results.append({
            "alarm": alarm_name,
            "state": state,
            "decision": decision,
            "recovery_status": recovery_status,
            "instance_id": INSTANCE_ID
        })

    return {
        "statusCode": 200,
        "body": json.dumps(results)
    }
