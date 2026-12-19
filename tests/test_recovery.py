from src.recovery.auto_recovery import recover_server


def test_healthy_server():
    result = recover_server("HEALTHY", [])

    assert result == "HEALTHY"


def test_recovery_recommended(capsys):
    result = recover_server(
        "WARNING",
        ["High CPU usage detected: 95%"]
    )

    assert result == "RECOVERY_RECOMMENDED"

    captured = capsys.readouterr()

    assert "AUTO RECOVERY" in captured.out
    assert "Problem detected." in captured.out
    assert "RECOVERY_RECOMMENDED" in captured.out
