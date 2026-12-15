
CPU_THRESHOLD = 80
RAM_THRESHOLD = 80
DISK_THRESHOLD = 90


def check_server_health(cpu, ram, disk):

    alerts = []

    if cpu > CPU_THRESHOLD:
        alerts.append(
            f"High CPU usage detected: {cpu}%"
        )

    if ram > RAM_THRESHOLD:
        alerts.append(
            f"High RAM usage detected: {ram}%"
        )

    if disk > DISK_THRESHOLD:
        alerts.append(
            f"High Disk usage detected: {disk}%"
        )

    if alerts:
        return "WARNING", alerts

    return "HEALTHY", []
