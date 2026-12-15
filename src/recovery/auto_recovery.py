
import logging
from pathlib import Path
from datetime import datetime


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

recovery_logger = logging.getLogger("recovery")
recovery_logger.setLevel(logging.INFO)

if not recovery_logger.handlers:

    handler = logging.FileHandler(
        LOG_DIR / "recovery.log"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    handler.setFormatter(formatter)
    recovery_logger.addHandler(handler)


def recover_server(status, alerts):

    if status != "WARNING":
        return "HEALTHY"

    print("\n======================================")
    print("         AUTO RECOVERY")
    print("======================================")

    print("Problem detected.")
    print("Starting recovery analysis...")

    recovery_logger.warning(
        "Recovery analysis started"
    )

    for alert in alerts:

        print("Investigating:", alert)

        recovery_logger.warning(
            "Detected issue: %s", alert
        )

    decision = "RECOVERY_RECOMMENDED"

    print("\nRecovery analysis completed.")
    print("Decision:", decision)
    print("Manual investigation may be required.")

    recovery_logger.info(
        "Recovery decision: %s", decision
    )

    return decision
