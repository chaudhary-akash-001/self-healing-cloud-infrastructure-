import sys
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
import boto3

# Prevent real AWS credential lookup during test collection.
boto3.setup_default_session(
    aws_access_key_id='testing',
    aws_secret_access_key='testing',
    region_name='ap-southeast-2'
)
from botocore.exceptions import ClientError

LAMBDA_DIR = (
    Path(__file__).resolve().parents[1]
    / "lambda"
    / "recovery_handler"
)

sys.path.insert(0, str(LAMBDA_DIR))

import lambda_function as handler


def make_event(alarm_name="self-healing-high-cpu-alarm",
               state="ALARM"):

    message = {
        "AlarmName": alarm_name,
        "NewStateValue": state,
        "NewStateReason": "Testing recovery"
    }

    return {
        "Records": [{
            "Sns": {
                "Message": json.dumps(message)
            }
        }]
    }


def make_context():
    return SimpleNamespace(
        aws_request_id="test-request-123"
    )


def test_healthy_alarm_is_ignored(monkeypatch):

    recovery = Mock()
    monkeypatch.setattr(handler, "recover_server", recovery)

    result = handler.lambda_handler(
        make_event(state="OK"),
        make_context()
    )

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []
    recovery.assert_not_called()


def test_unexpected_alarm_is_ignored(monkeypatch):

    recovery = Mock()
    monkeypatch.setattr(handler, "recover_server", recovery)

    result = handler.lambda_handler(
        make_event(alarm_name="unexpected-alarm"),
        make_context()
    )

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []
    recovery.assert_not_called()


def test_invalid_json_is_ignored():

    event = {
        "Records": [{
            "Sns": {
                "Message": "invalid-json"
            }
        }]
    }

    result = handler.lambda_handler(event, make_context())

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []


def test_recovery_recommended_in_dry_run_mode(monkeypatch):

    monkeypatch.setattr(
        handler,
        "recover_server",
        lambda status, issues: "RECOVERY_RECOMMENDED"
    )

    monkeypatch.setattr(
        handler,
        "ENABLE_AUTO_REBOOT",
        False
    )

    mock_ec2 = Mock()

    mock_ec2.reboot_instances.side_effect = ClientError(
        {
            "Error": {
                "Code": "DryRunOperation",
                "Message": "Permission verified"
            }
        },
        "RebootInstances"
    )

    monkeypatch.setattr(handler, "ec2", mock_ec2)

    result = handler.lambda_handler(
        make_event(),
        make_context()
    )

    body = json.loads(result["body"])

    assert result["statusCode"] == 200
    assert body[0]["decision"] == "RECOVERY_RECOMMENDED"
    assert body[0]["recovery_status"] == "RECOMMENDED"

    mock_ec2.reboot_instances.assert_called_once_with(
        InstanceIds=[handler.INSTANCE_ID],
        DryRun=True
    )

