
"""
RequestUtils class

This class contains all common HTTP methods used in the project:
GET, POST, PUT, PATCH and DELETE.

All HTTP methods use one unified request handler.

The handler is responsible for sending requests, logging request
and response information, handling JSON responses and returning
either a JSON dictionary or the complete Response object.
"""

import requests


class RequestUtils:

    # Handle all HTTP requests through one common method
    def _request_handler(self, method: str, url: str,
                         return_json=True, **kwargs):
        """
        Send an HTTP request and handle the response.

        Args:
            method (str): HTTP method (GET, POST, PUT, PATCH or DELETE).
            url (str): Endpoint URL.
            return_json (bool): If True, return the response as JSON when possible.
            **kwargs: Additional arguments passed to the requests library.

        Returns:
            dict, str, None or Response: Response data as JSON or text,
            None if the response body is empty, or the complete Response object.
        """

        print("\n========== REQUEST ==========")
        print(f"Method: {method}")
        print(f"URL: {url}")

        # Hide sensitive authentication information in request logs
        request_headers = kwargs.get("headers", {}).copy()

        if "Cookie" in request_headers:
            request_headers["Cookie"] = "token=***"

        request_body = kwargs.get("json")

        if url.endswith("/auth") and isinstance(request_body, dict):
            request_body = request_body.copy()
            request_body["password"] = "***"

        print(f"Headers: {request_headers}")
        print(f"Request body: {request_body}")

        # Send HTTP request
        response = requests.request(
            method=method,
            url=url,
            timeout=10,
            **kwargs
        )

        # Hide authentication token in response logs
        response_body = response.text

        if url.endswith("/auth") and response.content:
            try:
                response_data = response.json()

                if "token" in response_data:
                    response_data["token"] = "***"

                response_body = str(response_data)

            except requests.exceptions.JSONDecodeError:
                pass

        print("\n========== RESPONSE ==========")
        print(f"Status code: {response.status_code}")
        print(f"Response body: {response_body}")
        print("==============================\n")

        # Return JSON dictionary if requested
        if return_json:
            if response.content:
                try:
                    return response.json()
                except requests.exceptions.JSONDecodeError:
                    return response.text

            return None

        # Return complete Response object
        return response

    # GET request
    def get(self, url: str, **kwargs):
        """
        Send a GET request to retrieve data from an API endpoint.

        Args:
            url (str): Endpoint URL.
            **kwargs: Additional request parameters.

        Returns:
            dict, str, None or Response: API response, depending on return_json.
        """

        return self._request_handler("GET", url, **kwargs)

    # POST request
    def post(self, url: str, **kwargs):
        """
        Send a POST request to create a resource or submit data.

        Args:
            url (str): Endpoint URL.
            **kwargs: Additional request parameters, such as headers and JSON body.

        Returns:
            dict, str, None or Response: API response, depending on return_json.
        """

        return self._request_handler("POST", url, **kwargs)

    # PUT request
    def put(self, url: str, **kwargs):
        """
        Send a PUT request to completely update an existing resource.

        Args:
            url (str): Endpoint URL.
            **kwargs: Additional request parameters, such as headers and JSON body.

        Returns:
            dict, str, None or Response: API response, depending on return_json.
        """

        return self._request_handler("PUT", url, **kwargs)

    # PATCH request
    def patch(self, url: str, **kwargs):
        """
        Send a PATCH request to partially update an existing resource.

        Args:
            url (str): Endpoint URL.
            **kwargs: Additional request parameters, such as headers and JSON body.

        Returns:
            dict, str, None or Response: API response, depending on return_json.
        """

        return self._request_handler("PATCH", url, **kwargs)

    # DELETE request
    def delete(self, url: str, **kwargs):
        """
        Send a DELETE request to remove an existing resource.

        Args:
            url (str): Endpoint URL.
            **kwargs: Additional request parameters, such as headers.

        Returns:
            dict, str, None or Response: API response, depending on return_json.
        """

        return self._request_handler("DELETE", url, **kwargs)
