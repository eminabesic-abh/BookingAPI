
"""
Positive API tests for the Restful Booker API.

These tests verify that the API handles valid requests
and returns the expected booking data.
"""


from base.base import Base
import pytest
from concurrent.futures import ThreadPoolExecutor, as_completed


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

        try:
            # Retrieve the created booking
            response = self.api.get_booking(booking_id)

            # Verify that the retrieved data matches the created data
            assert response == booking_data
        finally:
            # Delete the created booking
            self.api.delete_booking(booking_id, self.token)

    def test_get_all_booking_ids(self):
        """
        Verify that the API returns all booking IDs.
        Checks that the returned list is not empty and that
        all booking IDs are integers.
        """
        booking_ids = self.api.get_booking_ids()
        booking_ids = [booking["bookingid"] for booking in booking_ids]

        assert booking_ids, "API did not return any booking IDs."

        assert all(isinstance(booking_id, int) for booking_id in booking_ids), (
            "All booking IDs should be integers."
        )

    def test_booking_ids_are_unique(self):
        """
        Verify that all booking IDs returned by the API are unique.

        Checks that the list does not contain duplicate booking IDs.
        """
        booking_ids = self.api.get_booking_ids()
        booking_ids = [booking["bookingid"] for booking in booking_ids]

        assert len(booking_ids) == len(set(booking_ids)), (
            "Duplicate booking IDs were found."
        )

    @pytest.mark.regression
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

        try:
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
        finally:
            # Delete the created booking
            self.api.delete_booking(booking_id, self.token)

    @pytest.mark.regression
    @pytest.mark.parametrize(
        "filter_type",
        ["firstname", "lastname", "both"]
    )
    def test_booking_filter(self, filter_type):
        """
        Verify that bookings can be filtered by firstname, lastname and
        combination of those 2 filters.
        """

        # Generate booking data
        booking_data = self.generate_booking_data()
        created_booking_ids = []

        try:
            # Create a booking
            response = self.api.create_booking(**booking_data)
            booking_id = response["bookingid"]
            created_booking_ids.append(booking_id)

            # Prepare filter parameters based on the test scenario
            if filter_type == "firstname":
                filter_params = {
                    "firstname": booking_data["firstname"]
                }

            elif filter_type == "lastname":
                filter_params = {
                    "lastname": booking_data["lastname"]
                }

            else:
                filter_params = {
                    "firstname": booking_data["firstname"],
                    "lastname": booking_data["lastname"]
                }

            # Filter bookings
            response = self.api.get_booking_ids(
                params=filter_params
            )

            actual_booking_ids = {
                booking["bookingid"] for booking in response
            }

            # Verify that the booking was found
            assert booking_id in actual_booking_ids, (
                f"Booking {booking_id} was not found when filtering by "
                f"{filter_type}."
            )

        finally:
            # Clean up created booking
            for booking_id in created_booking_ids:
                self.api.delete_booking(booking_id, self.token)

    @pytest.mark.regression
    @pytest.mark.parametrize("depositpaid", [True, False])
    def test_booking_without_optional_fields(self, depositpaid):
        """
        Verify that a booking can be created without optional fields
        using both possible depositpaid values.
        """

        # Generate booking data and remove the optional field
        booking_data = self.generate_booking_data()
        booking_data.pop("additionalneeds")

        # Set the depositpaid value for this test execution
        booking_data["depositpaid"] = depositpaid

        created_booking_ids  = []

        try:
            # Create a booking without optional fields
            response = self.api.create_booking(**booking_data)
            booking_id = response["bookingid"]
            created_booking_ids.append(booking_id)

            # Verify that the booking was created with expected data
            assert response["booking"] == booking_data

        finally:
            # Clean up created booking
            for booking_id in created_booking_ids:
                self.api.delete_booking(booking_id, self.token)

    @pytest.mark.regression
    def test_create_multiple_bookings_with_same_name(self):
        """
        Verify that multiple bookings can be created with the same
        firstname and lastname but have unique booking IDs.
        """

        # Generate data for both bookings
        first_booking_data = self.generate_booking_data()
        second_booking_data = self.generate_booking_data()

        # Use the same firstname and lastname for both bookings
        second_booking_data.update({
            "firstname": first_booking_data["firstname"],
            "lastname": first_booking_data["lastname"]
        })

        created_booking_ids = []

        try:
            # Create the first booking
            first_response = self.api.create_booking(
                **first_booking_data
            )
            first_booking_id = first_response["bookingid"]
            created_booking_ids.append(first_booking_id)

            # Create the second booking
            second_response = self.api.create_booking(
                **second_booking_data
            )
            second_booking_id = second_response["bookingid"]
            created_booking_ids.append(second_booking_id)

            # Verify that both bookings received IDs
            assert first_booking_id is not None
            assert second_booking_id is not None

            # Verify that booking IDs are unique
            assert first_booking_id != second_booking_id

            # Retrieve both bookings
            first_booking = self.api.get_booking(first_booking_id)
            second_booking = self.api.get_booking(second_booking_id)

            # Verify that both bookings were saved correctly
            assert first_booking == first_booking_data
            assert second_booking == second_booking_data

        finally:
            # Clean up created bookings
            for booking_id in created_booking_ids:
                self.api.delete_booking(booking_id, self.token)


    def test_delete_booking(self):
        """
        Verify that an existing booking can be successfully deleted.
        """

        # Generate booking data
        booking_data = self.generate_booking_data()

        # Create a booking
        response = self.api.create_booking(**booking_data)
        booking_id = response["bookingid"]

        # Delete the booking
        delete_response = self.api.delete_booking(
            booking_id,
            self.token,
            return_json=False
        )

        # Verify successful deletion
        assert delete_response.status_code == 201, (
            f"Expected status code 201, but received "
            f"{delete_response.status_code}."
        )

        # Verify that deleted booking no longer exists
        get_response = self.api.get_booking(
            booking_id,
            return_json=False
        )

        assert get_response.status_code == 404, (
            "Booking still exists after deletion."
        )

    @pytest.mark.regression
    def test_create_multiple_bookings_in_parallel(self):
        """
        Verify that multiple bookings can be created simultaneously
        and receive unique booking IDs.
        Documentation: https://www.zetcode.com/python/concurrent-http-requests
        https://docs.python.org/3/library/concurrent.futures#interpreterpoolexecutor
        """

        # Generate data for both bookings
        first_booking_data = self.generate_booking_data()
        second_booking_data = self.generate_booking_data()

        created_bookings = []

        try:
            # Create both bookings simultaneously
            with ThreadPoolExecutor(max_workers=2) as executor:
                futures = {
                    executor.submit(
                        self.api.create_booking,
                        **first_booking_data
                    ): first_booking_data,
                    executor.submit(
                        self.api.create_booking,
                        **second_booking_data
                    ): second_booking_data
                }

                # Process responses as soon as requests are completed
                for future in as_completed(futures):
                    response = future.result()
                    booking_id = response["bookingid"]
                    expected_data = futures[future]

                    created_bookings.append(booking_id)

                    # Verify that the booking was created correctly
                    actual_data = self.api.get_booking(booking_id)

                    assert actual_data == expected_data, (
                        f"Booking {booking_id} does not match expected data."
                    )

            # Verify that both bookings received unique IDs
            assert len(set(created_bookings)) == 2, (
                f"Expected two unique booking IDs, received: {created_bookings}"
            )

        finally:
            # Clean up created bookings
            for booking_id in created_bookings:
                self.api.delete_booking(booking_id, self.token)
