
import psutil
import platform
import time
import logging

from pathlib import Path
from datetime import datetime

from src.monitoring.alerts import check_server_health
from src.recovery.auto_recovery import recover_server


# Monitoring configuration
CHECK_INTERVAL = 5

# Create logs directory
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "server.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


def get_system_metrics():

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    ram_usage = memory.percent

    disk = psutil.disk_usage("/")
    disk_usage = disk.percent

    return cpu_usage, ram_usage, disk_usage


def monitor_server():

    print("======================================")
    print("       SELF-HEALING CLOUD MONITOR")
    print("======================================")

    print("Operating System:", platform.system())
    print("Monitoring started...")
    print("Logs saved in logs/server.log")
    print("Press CTRL + C to stop monitoring.")

    logger.info("Server monitoring started")

    try:

        while True:

            cpu, ram, disk = get_system_metrics()

            print("\n--------------------------------------")
            print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

            print(f"CPU Usage: {cpu}%")
            print(f"RAM Usage: {ram}%")
            print(f"Disk Usage: {disk}%")

            # Check server health
            status, alerts = check_server_health(
                cpu, ram, disk
            )

            if status == "WARNING":

                print("\nSERVER WARNING DETECTED!")

                for alert in alerts:
                    print("ALERT:", alert)
                    logger.warning(alert)

                # Start recovery analysis
                recovery_status = recover_server(
                    status, alerts
                )

                print("Recovery Result:", recovery_status)

                logger.warning(
                    "Recovery result: %s",
                    recovery_status
                )

            else:

                print("SERVER STATUS: HEALTHY")

                logger.info(
                    "Server healthy: CPU=%s%% RAM=%s%% DISK=%s%%",
                    cpu, ram, disk
                )

            print("--------------------------------------")

            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:

        print("\nMonitoring stopped by user.")

        logger.info("Server monitoring stopped by user")


if __name__ == "__main__":
    monitor_server()
