"""
Authenticator module

This module contains the Authenticator class responsible for
authentication with the Restful Booker API.
The generated token is later used for authorized API operations such as
PUT, PATCH and DELETE.
"""

from config.config import BASE_URL, AUTH_USERNAME, AUTH_PASSWORD
from utils.request_utils import RequestUtils


class Authenticator:
    """
    Handle authentication with the Restful Booker API.

    Retrieves an authentication token used for authorized API operations.
    """

    def __init__(self):
        """
        Initialize the RequestUtils instance used for HTTP communication.
        """
        self.request_utils = RequestUtils()

    def get_token(self):
        """
        Authenticate with the Restful Booker API and retrieve an authentication token.

        Returns:
            str or None: Authentication token if login is successful,
            otherwise None.
        """
        # Authentication endpoint
        url = f"{BASE_URL}/auth"

        # Prepare authentication request body
        auth_data = {
            "username": AUTH_USERNAME,
            "password": AUTH_PASSWORD
        }

        # Send POST request and return the JSON response
        response = self.request_utils.post(
            url,
            json=auth_data,
            return_json=True
        )

        # Return the token if authentication is successful
        if isinstance(response, dict):
            return response.get("token")

        return None