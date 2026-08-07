import logging
import os

def setup_logger():
    """Set up a global logger for the project."""
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger("iot_assistant")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler("logs/iot_assistant.log")
    console_handler = logging.StreamHandler()

    formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
