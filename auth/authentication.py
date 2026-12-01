"""
Authenticator class

This class is responsible for authentication with the Restful Booker API.
It sends login credentials to the authentication endpoint and retrieves
an authentication token.

The generated token is later used for authorized API operations such as
PUT, PATCH and DELETE.
"""

from utils.request_utils import RequestUtils
from config.config import BASE_URL


class Authenticator:

    # Initialize RequestUtils to handle HTTP requests
    def __init__(self):
        self.request_utils = RequestUtils()

    # Send login credentials and retrieve the authentication token
    def get_token(self, username="admin", password="password123"):

        # Authentication endpoint
        url = f"{BASE_URL}/auth"

        # Prepare authentication request body
        auth_data = {
            "username": username,
            "password": password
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
