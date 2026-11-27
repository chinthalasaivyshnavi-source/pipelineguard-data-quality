import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


# Locate the project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load database settings from .env
load_dotenv(PROJECT_ROOT / ".env")


def get_connection():

    required_settings = [
        "DB_HOST",
        "DB_PORT",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD"
    ]

    missing_settings = [
        setting
        for setting in required_settings
        if not os.getenv(setting)
    ]

    if missing_settings:
        raise RuntimeError(
            f"Missing database settings: {missing_settings}"
        )

    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connect_timeout=5
    )

    return connection