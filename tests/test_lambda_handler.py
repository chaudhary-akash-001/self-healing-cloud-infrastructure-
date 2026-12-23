import json
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import boto3
from botocore.exceptions import ClientError

# Prevent real AWS credential lookup.
boto3.setup_default_session(
    aws_access_key_id="testing",
    aws_secret_access_key="testing",
    region_name="ap-southeast-2",
)

LAMBDA_DIR = Path(__file__).resolve().parents[1] / "lambda" / "recovery_handler"
sys.path.insert(0, str(LAMBDA_DIR))

import lambda_function as handler


def make_event(alarm_name="self-healing-high-cpu-alarm", state="ALARM"):
    message = {
        "AlarmName": alarm_name,
        "NewStateValue": state,
        "NewStateReason": "Testing recovery",
    }
    return {"Records": [{"Sns": {"Message": json.dumps(message)}}]}


def make_context():
    return SimpleNamespace(aws_request_id="test-request-123")


def make_client_error(code):
    return ClientError(
        {"Error": {"Code": code, "Message": "Simulated test error"}},
        "RebootInstances",
    )


def setup_recovery(monkeypatch, auto_reboot=False):
    monkeypatch.setattr(
        handler, "recover_server", lambda status, alerts: "RECOVERY_RECOMMENDED"
    )
    monkeypatch.setattr(handler, "ENABLE_AUTO_REBOOT", auto_reboot)


def test_healthy_alarm_is_ignored(monkeypatch):
    recovery = Mock()
    monkeypatch.setattr(handler, "recover_server", recovery)

    result = handler.lambda_handler(make_event(state="OK"), make_context())

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []
    recovery.assert_not_called()


def test_unexpected_alarm_is_ignored(monkeypatch):
    recovery = Mock()
    monkeypatch.setattr(handler, "recover_server", recovery)

    result = handler.lambda_handler(
        make_event(alarm_name="unexpected-alarm"), make_context()
    )

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []
    recovery.assert_not_called()


def test_invalid_json_is_ignored():
    event = {"Records": [{"Sns": {"Message": "invalid-json"}}]}

    result = handler.lambda_handler(event, make_context())

    assert result["statusCode"] == 200
    assert json.loads(result["body"]) == []


def test_recovery_recommended_in_dry_run_mode(monkeypatch):
    setup_recovery(monkeypatch)

    mock_ec2 = Mock()
    mock_ec2.reboot_instances.side_effect = make_client_error("DryRunOperation")
    monkeypatch.setattr(handler, "ec2", mock_ec2)

    result = handler.lambda_handler(make_event(), make_context())
    body = json.loads(result["body"])

    assert body[0]["recovery_status"] == "RECOMMENDED"
    mock_ec2.reboot_instances.assert_called_once_with(
        InstanceIds=[handler.INSTANCE_ID], DryRun=True
    )


def test_permission_check_failed(monkeypatch):
    setup_recovery(monkeypatch)

    mock_ec2 = Mock()
    mock_ec2.reboot_instances.side_effect = make_client_error("UnauthorizedOperation")
    monkeypatch.setattr(handler, "ec2", mock_ec2)

    result = handler.lambda_handler(make_event(), make_context())
    body = json.loads(result["body"])

    assert body[0]["recovery_status"] == "PERMISSION_CHECK_FAILED"
    mock_ec2.reboot_instances.assert_called_once()


def test_actual_reboot_requested_when_enabled(monkeypatch):
    setup_recovery(monkeypatch, auto_reboot=True)

    mock_ec2 = Mock()
    mock_ec2.reboot_instances.side_effect = [
        make_client_error("DryRunOperation"),
        {},
    ]
    monkeypatch.setattr(handler, "ec2", mock_ec2)

    result = handler.lambda_handler(make_event(), make_context())
    body = json.loads(result["body"])

    assert body[0]["recovery_status"] == "REBOOT_REQUESTED"
    assert mock_ec2.reboot_instances.call_count == 2


def test_actual_reboot_failure(monkeypatch):
    setup_recovery(monkeypatch, auto_reboot=True)

    mock_ec2 = Mock()
    mock_ec2.reboot_instances.side_effect = [
        make_client_error("DryRunOperation"),
        make_client_error("InternalError"),
    ]
    monkeypatch.setattr(handler, "ec2", mock_ec2)

    result = handler.lambda_handler(make_event(), make_context())
    body = json.loads(result["body"])

    assert body[0]["recovery_status"] == "REBOOT_REQUEST_FAILED"
    assert mock_ec2.reboot_instances.call_count == 2
