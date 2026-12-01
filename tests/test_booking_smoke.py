from calendar import day_name

from base.base import Base

"""
Smoke tests for the Restful Booker API.

These tests verify that the main API functionalities are available.
"""


class TestBookingSmoke(Base):

    def test_api_health_check(self):
        # Send GET request to the health check endpoint
        response = self.api.ping()

        # Verify that the API is available
        assert response.status_code == 201

    def test_authentication(self):
        token = self.authenticator.get_token()

        assert isinstance(token, str) and token, \
            "Authentication token was not generated successfully."

    def test_create_booking(self):
        # Generate booking test data
        booking_data = self.generate_booking_data()

        # Create a new booking
        response = self.api.create_booking(
            firstname=booking_data["firstname"],
            lastname=booking_data["lastname"],
            totalprice=booking_data["totalprice"],
            depositpaid=booking_data["depositpaid"],
            bookingdates=booking_data["bookingdates"],
            additionalneeds=booking_data["additionalneeds"],
            return_json=True
        )

        # Verify that the booking was created successfully
        assert response is not None, "Response is empty."
        assert "bookingid" in response, "Booking ID is missing."
        assert "booking" in response, "Booking details are missing."

        # Verify that the returned booking data matches the request
        assert response["booking"] == booking_data

