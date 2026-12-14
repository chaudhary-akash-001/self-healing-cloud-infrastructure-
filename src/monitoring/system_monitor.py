
import psutil
import platform
from datetime import datetime


def get_system_metrics():

    cpu_usage = psutil.cpu_percent(interval=1)

    memory = psutil.virtual_memory()
    ram_usage = memory.percent

    disk = psutil.disk_usage("/")
    disk_usage = disk.percent

    system_name = platform.system()

    print("\n========== SERVER MONITOR ==========")
    print("Server OS:", system_name)
    print("Time:", datetime.now())
    print("------------------------------------")

    print("CPU Usage:", cpu_usage, "%")
    print("RAM Usage:", ram_usage, "%")
    print("Disk Usage:", disk_usage, "%")

    if cpu_usage > 80 or ram_usage > 80 or disk_usage > 90:
        print("\nSERVER STATUS: WARNING")
    else:
        print("\nSERVER STATUS: HEALTHY")

    print("====================================")


if __name__ == "__main__":
    get_system_metrics()
