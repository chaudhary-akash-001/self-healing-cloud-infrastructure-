from unittest.mock import patch

from src.monitoring import system_monitor


def test_get_system_metrics():
    with (
        patch.object(system_monitor.psutil, "cpu_percent", return_value=25.0),
        patch.object(
            system_monitor.psutil,
            "virtual_memory",
            return_value=type("Memory", (), {"percent": 40.0})(),
        ),
        patch.object(
            system_monitor.psutil,
            "disk_usage",
            return_value=type("Disk", (), {"percent": 50.0})(),
        ),
    ):
        cpu, ram, disk = system_monitor.get_system_metrics()

    assert cpu == 25.0
    assert ram == 40.0
    assert disk == 50.0


def test_monitor_server_healthy(capsys):
    with (
        patch.object(system_monitor, "get_system_metrics", return_value=(20, 30, 40)),
        patch.object(system_monitor, "CHECK_INTERVAL", 0),
        patch.object(system_monitor.time, "sleep", side_effect=KeyboardInterrupt),
        patch.object(system_monitor, "recover_server") as recovery,
    ):
        system_monitor.monitor_server()

    output = capsys.readouterr().out

    assert "SERVER STATUS: HEALTHY" in output
    assert "Monitoring stopped by user." in output
    recovery.assert_not_called()


def test_monitor_server_warning(capsys):
    with (
        patch.object(system_monitor, "get_system_metrics", return_value=(95, 40, 50)),
        patch.object(system_monitor, "CHECK_INTERVAL", 0),
        patch.object(system_monitor.time, "sleep", side_effect=KeyboardInterrupt),
        patch.object(
            system_monitor,
            "check_server_health",
            return_value=("WARNING", ["High CPU usage detected: 95%"]),
        ),
        patch.object(
            system_monitor,
            "recover_server",
            return_value="RECOVERY_RECOMMENDED",
        ) as recovery,
    ):
        system_monitor.monitor_server()

    output = capsys.readouterr().out

    assert "SERVER WARNING DETECTED!" in output
    assert "High CPU usage detected: 95%" in output
    assert "RECOVERY_RECOMMENDED" in output
    recovery.assert_called_once()
