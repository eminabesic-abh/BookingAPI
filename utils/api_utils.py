
"""
APIUtils class

This class represents the Booking service of the Restful Booker API.

It contains methods for all Booking endpoints, including retrieving,
creating, updating, partially updating and deleting bookings.

Each method prepares the required URL, headers and request body,
then delegates the HTTP request to RequestUtils.
"""

from utils.request_utils import RequestUtils


class APIUtils:

    # Base URL of the Restful Booker API
    BASE_URL = "https://restful-booker.herokuapp.com"

    # Initialize RequestUtils
    def __init__(self):
        self.request_utils = RequestUtils()

    # Create common request headers
    def create_headers(self, token=None):

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }

        # Add authentication token when required
        if token:
            headers["Cookie"] = f"token={token}"

        return headers

    # Get all booking IDs
    def get_booking_ids(self, return_json=False, **kwargs):

        url = f"{self.BASE_URL}/booking"

        return self.request_utils.get(
            url,
            headers=self.create_headers(),
            return_json=return_json,
            **kwargs
        )

    # Check if the API is available
    def ping(self, return_json=False, **kwargs):

        url = f"{self.BASE_URL}/ping"

        return self.request_utils.get(
            url,
            return_json=return_json,
            **kwargs
        )
    # Get a specific booking by ID
    def get_booking(self, booking_id, return_json=False, **kwargs):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        return self.request_utils.get(
            url,
            headers=self.create_headers(),
            return_json=return_json,
            **kwargs
        )

    # Create a new booking
    def create_booking(self, firstname, lastname, totalprice,
                       depositpaid, bookingdates,
                       return_json=False, **kwargs):

        url = f"{self.BASE_URL}/booking"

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
                       return_json=False, **kwargs):

        url = f"{self.BASE_URL}/booking/{booking_id}"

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
                               return_json=False, **kwargs):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        return self.request_utils.patch(
            url,
            headers=self.create_headers(token),
            json=kwargs,
            return_json=return_json
        )

    # Delete an existing booking
    def delete_booking(self, booking_id, token, return_json=False):

        url = f"{self.BASE_URL}/booking/{booking_id}"

        return self.request_utils.delete(
            url,
            headers=self.create_headers(token),
            return_json=return_json
        )
