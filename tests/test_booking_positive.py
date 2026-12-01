
"""
Positive API tests for the Restful Booker API.

These tests verify that the API handles valid requests
and returns the expected booking data.
"""
from reprlib import recursive_repr
from xml.dom import registerDOMImplementation

from sqlalchemy.sql.coercions import RoleImpl

from base.base import Base


class TestBookingPositive(Base):
    """
    Verify positive scenarios for the Booking API.
    """

    def test_get_booking(self):
        """
        Verify that a newly created booking can be retrieved successfully.
        """

        # Generate booking test data
        booking_data = self.generate_booking_data()

        # Create a booking
        create_response = self.api.create_booking(
            **booking_data,
            return_json=True
        )

        # Extract the booking ID
        booking_id = create_response["bookingid"]

        # Retrieve the created booking
        response = self.api.get_booking(booking_id)

        # Verify that the retrieved data matches the created data
        assert response == booking_data

    def test_update_and_partial_update_booking(self):
        """
        Verify that a booking can be completely updated using PUT
        and partially updated using PATCH.
        """

        # Generate initial booking data
        initial_data = self.generate_booking_data()

        # Create a booking
        create_response = self.api.create_booking(
            **initial_data,
            return_json=True
        )

        booking_id = create_response["bookingid"]

        # Generate new data for complete booking update
        updated_data = self.generate_booking_data()

        # Completely update the booking using PUT
        put_response = self.api.update_booking(
            booking_id,
            self.token,
            **updated_data,
            return_json=True
        )

        # Verify that PUT updated all booking fields
        assert put_response == updated_data

        # Prepare data for partial update
        patch_data = {
            "firstname": self.fake.first_name(),
            "totalprice": self.fake.random_int(min=100, max=2000)
        }

        # Partially update the booking using PATCH
        self.api.partial_update_booking(
            booking_id,
            self.token,
            **patch_data,
            return_json=True
        )

        # Retrieve the booking after PATCH
        final_response = self.api.get_booking(booking_id)

        # Prepare expected booking data after partial update
        expected_data = updated_data.copy()
        expected_data.update(patch_data)

        # Verify that updated fields have new values
        assert final_response["firstname"] == patch_data["firstname"]
        assert final_response["totalprice"] == patch_data["totalprice"]

        # Verify that all other fields remain unchanged
        assert final_response == expected_data
