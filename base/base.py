from faker import Faker
from auth.authentication import Authenticator
from utils.api_utils import APIUtils

"""
Base class

This class contains common functionality shared across test classes.
It initializes authentication and API objects and generates dynamic
booking test data using Faker.
"""


class Base:

    # Initialize shared objects before each test
    def setup_method(self):

        self.authenticator = Authenticator()
        self.api = APIUtils()
        self.fake = Faker()

        self.token = self.authenticator.get_token()

    # Generate random booking dates
    def generate_bookingdates(self):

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

    # Generate complete booking data
    def generate_booking_data(self):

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
