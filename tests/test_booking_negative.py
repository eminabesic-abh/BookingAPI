
"""
Negative API tests for the Restful Booker API.

These tests verify that the API handles invalid requests
and returns the expected error responses.
"""

import pytest
from base.base import Base
from datetime import datetime, timedelta
from config.config import BASE_URL

@pytest.mark.regression
class TestBookingNegative(Base):
    """
       Verify negative scenarios for the Booking API.

       These tests verify that the API handles invalid requests
       and returns the expected error responses.
       """

    def test_get_non_existing_booking(self):
        """
        Verify that API returns 404 when requesting a non-existing booking.

        Generates a booking ID based on the highest existing ID.
        """

        # Retrieve all existing booking IDs
        booking_ids = self.get_all_booking_ids()

        # Generate a non-existing booking ID
        booking_id = max(booking_ids) + 1000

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
        response = self.api.get_booking(
            booking_id,
            return_json=False
        )

        # Verify that API returns 404 Not Found
        assert response.status_code == 404, (
            f"Expected status code 404 for invalid booking ID, "
            f"but received {response.status_code}."
        )

    @pytest.mark.parametrize("missing_field", ["firstname", "lastname"])
    def test_create_booking_without_required_fields(self, missing_field):
        """
        Verify that API handles booking creation when a required field is missing.
        """
        # Generate booking data
        booking_data = self.generate_booking_data()

        # Remove one required field
        booking_data.pop(missing_field)

        # Send POST request with incomplete booking data
        response = self.api.request_utils.post(
            f"{BASE_URL}/booking",
            json=booking_data,
            headers=self.api.create_headers(),
            return_json=False
        )

        # Verify that API returns the expected error response
        assert response.status_code == 500, (
            f"Expected status code 500 when {missing_field} is missing, "
            f"but received {response.status_code}."
        )

    @pytest.mark.xfail(reason="API accepts checkin date to be greater than checkout date.")
    def test_create_booking_with_invalid_dates(self):
        """
        Verify that API rejects booking creation when checkout date
        is earlier than check-in date.
        """
        # Generate booking data
        booking_data = self.generate_booking_data()

        # Generate a dynamic check-in date
        checkin_date = datetime.now() + timedelta(days=30)

        # Set checkout date one year before check-in date
        checkout_date = checkin_date - timedelta(days=365)

        booking_data["bookingdates"]["checkin"] = checkin_date.strftime("%Y-%m-%d")
        booking_data["bookingdates"]["checkout"] = checkout_date.strftime("%Y-%m-%d")

        # Send POST request with invalid booking dates
        response = self.api.request_utils.post(
            f"{BASE_URL}/booking",
            json=booking_data,
            headers=self.api.create_headers(),
            return_json=False
        )

        # Verify that API rejects the booking with invalid dates
        assert response.status_code != 200, (
            "API accepted a booking with checkout date earlier than check-in date."
        )

    @pytest.mark.xfail(reason="API accepts negative totalprice")
    def test_create_booking_with_invalid_totalprice(self):
        """
        Verify that API rejects booking creation when totalprice
        has a negative value.
        """
        # Generate booking data
        booking_data = self.generate_booking_data()

        # Set a negative totalprice value
        booking_data["totalprice"] = -100

        # Send POST request with invalid total price (negative value)
        response = self.api.request_utils.post(
            f"{BASE_URL}/booking",
            json=booking_data,
            headers=self.api.create_headers(),
            return_json=False
        )

        # Verify that API rejects the booking with a negative totalprice
        assert response.status_code != 200, (
            "API accepted a booking with a negative totalprice value."
        )

    def test_update_booking_without_authentication(self):
        """
        Verify that API rejects booking update without authentication.
        """
        # Create a booking
        booking_data = self.generate_booking_data()
        booking = self.api.create_booking(**booking_data)

        booking_id = booking["bookingid"]

        # Attempt to update booking without an authentication token
        response = self.api.update_booking(
            booking_id,
            None,
            **booking_data,
            return_json=False
        )

        # Verify that API rejects the unauthorized request
        assert response.status_code == 403, (
            f"Expected status code 403 without authentication, "
            f"but received {response.status_code}."
        )

    def test_delete_booking_without_authentication(self):
        """
        Verify that API rejects booking deletion without authentication.
        """
        # Create a booking
        booking_data = self.generate_booking_data()
        booking = self.api.create_booking(**booking_data)

        booking_id = booking["bookingid"]

        # Attempt to delete booking without an authentication token
        response = self.api.delete_booking(
            booking_id,
            None,
            return_json=False
        )

        # Verify that API rejects the unauthorized request
        assert response.status_code == 403, (
            f"Expected status code 403 without authentication, "
            f"but received {response.status_code}."
        )
