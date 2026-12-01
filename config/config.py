
"""
Configuration file

This file contains central configuration values
used across the API automation project.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

# Base URL of the application under test
BASE_URL =os.getenv("BASE_URL")

AUTH_USERNAME = os.getenv("AUTH_USERNAME")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD")

# Validate required configuration values
if not BASE_URL:
    raise ValueError(
        "BASE_URL not found. Check config/config.py."
    )

if not AUTH_USERNAME:
    raise ValueError(
        "AUTH_USERNAME not found. "
        "Create config/.env with AUTH_USERNAME."
    )

if not AUTH_PASSWORD:
    raise ValueError(
        "AUTH_PASSWORD not found. "
        "Create config/.env with AUTH_PASSWORD."
    )