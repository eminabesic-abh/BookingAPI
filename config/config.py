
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
BASE_URL = "https://restful-booker.herokuapp.com"

AUTH_USERNAME = os.getenv("AUTH_USERNAME")
AUTH_PASSWORD = os.getenv("AUTH_PASSWORD")