
import logging
from datetime import datetime


logger = logging.getLogger("recovery_verification")


def verify_recovery(before_status, after_status):

    print("\n======================================")
    print("       RECOVERY VERIFICATION")
    print("======================================")

    print("Before Recovery:", before_status)
    print("After Recovery:", after_status)

    if after_status == "HEALTHY":

        result = "RECOVERY_SUCCESSFUL"

        print("\nRecovery verification successful!")
        print("Server is healthy.")

        logger.info(
            "%s at %s",
            result,
            datetime.now()
        )

    else:

        result = "RECOVERY_FAILED"

        print("\nRecovery verification failed.")
        print("Further investigation required.")

        logger.warning(
            "%s at %s",
            result,
            datetime.now()
        )

    return result
