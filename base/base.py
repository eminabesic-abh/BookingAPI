"""

Base module

This module contains the Base class with common functionality
shared across test classes, including initialization of API
objects and generation of dynamic booking test data.
"""


from faker import Faker
from auth.authentication import Authenticator
from utils.api_utils import APIUtils


class Base:
    """
    Provide common functionality for API test classes.

    Initializes shared objects and generates dynamic booking test data.
    """

    def setup_method(self):
        """
        Initialize shared objects before each test.

        Creates instances of Authenticator, APIUtils and Faker,
        then retrieves an authentication token for API requests.

        Returns:
            None
        """

        self.authenticator = Authenticator()
        self.api = APIUtils()
        self.fake = Faker()

        self.token = self.authenticator.get_token()

    def generate_bookingdates(self):
        """
        Generate random check-in and check-out dates for a booking.

        Check-in is generated between 1 and 30 days from today,
        while check-out is generated between 31 and 60 days from today.

        Returns:
            dict: Dictionary containing check-in and check-out dates
            in ISO format (YYYY-MM-DD).
        """

        checkin = self.fake.date_between(
            start_date="+1d",
            end_date="+30d"
        )

        checkout = self.fake.date_between(
            start_date="+31d",
            end_date="+60d"
        )

        return {
            "checkin": checkin.isoformat(),
            "checkout": checkout.isoformat()
        }

    def generate_booking_data(self):
        """
        Generate complete booking data with random values using Faker.

        Generates a first name, last name, total price, deposit status,
        booking dates and additional needs.

        Returns:
            dict: Dictionary containing all required and optional
            booking information.
        """

        return {
            "firstname": self.fake.first_name(),
            "lastname": self.fake.last_name(),
            "totalprice": self.fake.random_int(min=50, max=1000),
            "depositpaid": self.fake.boolean(),
            "bookingdates": self.generate_bookingdates(),
            "additionalneeds": self.fake.random_element(
                elements=["Breakfast", "Lunch", "Dinner", "None"]
            )
        }

    def get_all_booking_ids(self):
        """
        Retrieve all booking IDs from the API.

        Returns:
            list: A list containing all booking IDs.
        """
        booking_ids = self.api.get_booking_ids()
        return [booking["bookingid"] for booking in booking_ids]