from src.recovery.recovery_verification import verify_recovery


def test_recovery_successful(capsys):
    result = verify_recovery("WARNING", "HEALTHY")

    assert result == "RECOVERY_SUCCESSFUL"

    captured = capsys.readouterr()
    assert "Server is healthy." in captured.out


def test_recovery_failed(capsys):
    result = verify_recovery("WARNING", "WARNING")

    assert result == "RECOVERY_FAILED"

    captured = capsys.readouterr()
    assert "Further investigation required." in captured.out
