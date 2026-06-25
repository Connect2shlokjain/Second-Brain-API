"""
Centralized logging configuration.

All modules in the application use the same logger instance.
Logs are written both to the console and to logs/app.log.
"""

import logging
import os


# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)


def setup_logger():
    logger = logging.getLogger("second_brain")

    # Avoid duplicate handlers on reload
    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    # Console logs
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # File logs
    file_handler = logging.FileHandler("logs/app.log")
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger


logger = setup_logger()