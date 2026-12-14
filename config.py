
from pathlib import Path
import os


# Project root directory
BASE_DIR = Path(__file__).resolve().parent


class Config:

    # Application settings
    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "development-key-change-before-deployment"
    )

    DEBUG = True

    # Dataset paths
    RAW_DATA_DIR = BASE_DIR / "data" / "raw"

    PROCESSED_DATA_DIR = BASE_DIR / "data" / "processed"

    # Database configuration
    DATABASE_URL = (
        f"sqlite:///{BASE_DIR / 'data' / 'aml_analytics.db'}"
    )

    # Flask settings
    JSON_SORT_KEYS = False
