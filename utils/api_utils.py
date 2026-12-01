"""
APIUtils class

This class represents the Booking service of the Restful Booker API.

It contains methods for all Booking endpoints, including retrieving,
creating, updating, partially updating and deleting bookings.

Each method prepares the required URL, headers and request body,
then delegates the HTTP request to RequestUtils.
"""
from typing import Protocol

from utils.request_utils import RequestUtils
from config.config import BASE_URL


class APIUtils:

    # Initialize RequestUtils
    def __init__(self):
        """
        Initialize the RequestUtils instance for handling API requests.
        """

        self.request_utils = RequestUtils()

    # Create common request headers
    def create_headers(self, token=None):
        """
        Create common HTTP headers for API requests.

        Args:
            token (str, optional): Authentication token used for authorized requests.

        Returns:
            dict: HTTP headers containing content type, accept type
            and authentication token when provided.
        """

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

        # Add authentication token when required
        if token:
            headers["Cookie"] = f"token={token}"

        return headers

    # Get all booking IDs
    def get_booking_ids(self, return_json=True, **kwargs):
        """
        Retrieve the IDs of all existing bookings.

        Args:
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Additional request parameters.

        Returns:
            dict, list or Response: API response containing booking IDs.
        """

        url = f"{BASE_URL}/booking"

        return self.request_utils.get(
            url,
            headers=self.create_headers(),
            return_json=return_json,
            **kwargs
        )

    # Check if the API is available
    def ping(self, return_json=False, **kwargs):
        """
        Check whether the Restful Booker API is available.

        Args:
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Additional request parameters.

        Returns:
            Response: API response from the health check endpoint.
        """

        url = f"{BASE_URL}/ping"

        return self.request_utils.get(
            url,
            return_json=return_json,
            **kwargs
        )
    # Get a specific booking by ID
    def get_booking(self, booking_id, return_json=True, **kwargs):
        """
        Retrieve a specific booking by its ID.

        Args:
            booking_id (int): ID of the booking to retrieve.
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Additional request parameters.

        Returns:
            dict or Response: Booking details returned by the API.
        """

        url = f"{BASE_URL}/booking/{booking_id}"

        return self.request_utils.get(
            url,
            headers=self.create_headers(),
            return_json=return_json,
            **kwargs
        )

    # Create a new booking
    def create_booking(self, firstname, lastname, totalprice,
                       depositpaid, bookingdates,
                       return_json=True, **kwargs):
        """
        Create a new booking with the provided information.

        Args:
            firstname (str): Guest's first name.
            lastname (str): Guest's last name.
            totalprice (int): Total booking price.
            depositpaid (bool): Indicates whether the booking is paid.
            bookingdates (dict): Check-in and check-out dates.
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Optional booking fields.

        Returns:
            dict or Response: Response containing the created booking details.
        """

        url = f"{BASE_URL}/booking"

        # Prepare booking request body
        booking_data = {
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": depositpaid,
            "bookingdates": bookingdates
        }

        # Add optional booking fields
        booking_data.update(kwargs)

        return self.request_utils.post(
            url,
            headers=self.create_headers(),
            json=booking_data,
            return_json=return_json
        )

    # Update an existing booking
    def update_booking(self, booking_id, token, firstname, lastname,
                       totalprice, depositpaid, bookingdates,
                       return_json=True, **kwargs):
        """
        Completely update an existing booking.

        Args:
            booking_id (int): ID of the booking to update.
            token (str): Authentication token.
            firstname (str): Guest's first name.
            lastname (str): Guest's last name.
            totalprice (int): Total booking price.
            depositpaid (bool): Indicates whether the booking is paid.
            bookingdates (dict): Updated check-in and check-out dates.
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Optional booking fields.

        Returns:
            dict or Response: API response after updating the booking.
        """

        url = f"{BASE_URL}/booking/{booking_id}"

        # Prepare updated booking request body
        booking_data = {
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": depositpaid,
            "bookingdates": bookingdates
        }

        # Add optional booking fields
        booking_data.update(kwargs)

        return self.request_utils.put(
            url,
            headers=self.create_headers(token),
            json=booking_data,
            return_json=return_json
        )

    # Partially update an existing booking
    def partial_update_booking(self, booking_id, token,
                               return_json=True, **kwargs):
        """
        Partially update an existing booking.

        Args:
            booking_id (int): ID of the booking to update.
            token (str): Authentication token.
            return_json (bool): Determines whether to return JSON data.
            **kwargs: Booking fields to be updated.

        Returns:
            dict or Response: API response after the partial update.
        """

        url = f"{BASE_URL}/booking/{booking_id}"

        return self.request_utils.patch(
            url,
            headers=self.create_headers(token),
            json=kwargs,
            return_json=return_json
        )

    # Delete an existing booking
    def delete_booking(self, booking_id, token, return_json=False):
        """
        Delete an existing booking.

        Args:
            booking_id (int): ID of the booking to delete.
            token (str): Authentication token.
            return_json (bool): Determines whether to return JSON data.

        Returns:
            dict, str, None or Response: API response after deletion.
        """

        url = f"{BASE_URL}/booking/{booking_id}"

        return self.request_utils.delete(
            url,
            headers=self.create_headers(token),
            return_json=return_json
        )
