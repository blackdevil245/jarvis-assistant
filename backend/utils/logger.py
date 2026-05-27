"""Logging configuration and management."""
import logging
import os
import sys
from typing import Optional
import json
from datetime import datetime

def setup_logger(name: str = "jarvis", log_level: Optional[str] = None, log_file: Optional[str] = None, log_format: str = "standard") -> logging.Logger:
    log_level = log_level or os.getenv("LOG_LEVEL", "INFO")
    log_file = log_file or os.getenv("LOG_FILE")
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, log_level))
    logger.handlers.clear()
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    if log_file:
        os.makedirs(os.path.dirname(log_file), exist_ok=True)
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    return logger

logger = setup_logger()