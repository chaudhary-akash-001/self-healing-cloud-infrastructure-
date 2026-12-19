from src.monitoring.alerts import check_server_health


def test_all_resources_healthy():
    status, alerts = check_server_health(40, 50, 60)

    assert status == "HEALTHY"
    assert alerts == []


def test_high_cpu_usage():
    status, alerts = check_server_health(95, 50, 60)

    assert status == "WARNING"
    assert "High CPU usage detected: 95%" in alerts


def test_multiple_resource_warnings():
    status, alerts = check_server_health(95, 90, 95)

    assert status == "WARNING"
    assert len(alerts) == 3
