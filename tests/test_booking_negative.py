
"""
Negative API tests for the Restful Booker API.

These tests verify that the API handles invalid requests
and returns the expected error responses.
"""

from base.base import Base


class TestBookingNegative(Base):

    def test_get_non_existing_booking(self):
        """
        Verify that API returns 404 when requesting a non-existing booking.
        """

        # Define a booking ID that should not exist
        booking_id = 999999999

        # Send GET request for the non-existing booking
        response = self.api.get_booking(
            booking_id,
            return_json=False
        )

        # Verify that API returns 404 Not Found
        assert response.status_code == 404, (
            f"Expected status code 404, but received "
            f"{response.status_code}."
        )

    def test_get_booking_with_invalid_id(self):
        """
        Verify that API returns 404 when requesting a booking with an invalid ID.
        """

        # Define an invalid booking ID
        booking_id = "fake id"

        # Send GET request with an invalid booking ID
        result = self.api.get_booking(booking_id, return_json=False)

        # Verify that API returns 404 Not Found
        assert result.status_code == 404