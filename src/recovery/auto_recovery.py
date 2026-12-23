import logging
from pathlib import Path

# AWS Lambda provides /tmp as writable ephemeral storage.
LOG_DIR = Path("/tmp/self-healing-logs")  # nosec B108
LOG_DIR.mkdir(parents=True, exist_ok=True)

recovery_logger = logging.getLogger("recovery")
recovery_logger.setLevel(logging.INFO)

if not recovery_logger.handlers:
    handler = logging.FileHandler(LOG_DIR / "recovery.log")

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

    handler.setFormatter(formatter)
    recovery_logger.addHandler(handler)


def recover_server(status, alerts):
    if status != "WARNING":
        return "HEALTHY"

    print("AUTO RECOVERY")
    print("Problem detected. Starting recovery analysis...")

    recovery_logger.warning("Recovery analysis started")

    for alert in alerts:
        print("Investigating:", alert)
        recovery_logger.warning("Detected issue: %s", alert)

    decision = "RECOVERY_RECOMMENDED"

    recovery_logger.info("Recovery decision: %s", decision)

    print("Recovery decision:", decision)
    print("Manual investigation may be required.")

    return decision
