
"""
Configuration module.

Loads central configuration values from the .env file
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
        "BASE_URL not found. Create config/.env with BASE_URL."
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