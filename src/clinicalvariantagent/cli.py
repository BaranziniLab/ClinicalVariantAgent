"""Command-line entry point for ClinicalVariantAgent."""

import logging
import os

from clinicalvariantagent.server import main as server_main

logger = logging.getLogger("ClinicalVariantAgent")


def main() -> None:
    log_level = os.getenv("CLINICAL_VARIANT_LOG_LEVEL", "INFO")
    logging.basicConfig(level=getattr(logging, log_level.upper(), logging.INFO))
    logger.info("Starting ClinicalVariantAgent")
    server_main(log_level=log_level)


if __name__ == "__main__":
    main()
