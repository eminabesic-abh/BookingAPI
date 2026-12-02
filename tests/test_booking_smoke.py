"""
Smoke tests for the Restful Booker API.

These tests verify that the main API functionalities are available.
"""

from base.base import Base
import pytest


class TestBookingSmoke(Base):
    """
     Verify the availability of the main Restful Booker API functionalities.

     Inherits common setup and helper methods from Base.
     """

    def test_api_health_check(self):
        """
        Verify that the Restful Booker API is available.

        Sends a GET request to the health check endpoint
        and verifies that the API returns HTTP 201.
        """
        # Send GET request to the health check endpoint
        response = self.api.ping()

        # Verify that the API is available
        assert response.status_code == 201

    def test_authentication(self):
        """
        Verify that authentication with the Restful Booker API is successful.

        Requests an authentication token and checks that
        a valid, non-empty string is returned.
        """

        token = self.authenticator.get_token()

        assert isinstance(token, str) and token, \
            "Authentication token was not generated successfully."

    @pytest.mark.regression
    def test_create_booking(self):
        """
        Verify that a new booking can be created successfully.

        Generates random booking data, sends a POST request
        to create a booking and verifies that the response
        contains a booking ID and booking details matching
        the submitted data.
        """

        # Generate booking test data
        booking_data = self.generate_booking_data()

        # Create a new booking
        # note: I used this way and different way of sending data in positive tests
        response = self.api.create_booking(
            firstname=booking_data["firstname"],
            lastname=booking_data["lastname"],
            totalprice=booking_data["totalprice"],
            depositpaid=booking_data["depositpaid"],
            bookingdates=booking_data["bookingdates"],
            additionalneeds=booking_data["additionalneeds"]
        )

        # Verify that the booking was created successfully
        assert response is not None, "Response is empty."
        assert "bookingid" in response, "Booking ID is missing."
        assert "booking" in response, "Booking details are missing."

        # Verify that the returned booking data matches the request
        assert response["booking"] == booking_data

