import pytest 
from source.constant import BookingData
from clients.booking_client import BookingClient
from models.booking_models import BookingDates, Booking
from source.settings import settings
import base64


@pytest.fixture(scope="session")
def booking_client():
    return BookingClient(base_url=settings.base_url)


@pytest.fixture(scope="session")
def valid_booking_payload():
    return Booking(
        firstname=BookingData.FIRSTNAME.value,
        lastname=BookingData.LASTNAME.value,
        totalprice=1001,
        depositpaid=True,
        bookingdates=BookingDates(
            checkin="2026-01-01",
            checkout="2026-01-01"
        ),
        additionalneeds="Breakfast"
    )


@pytest.fixture(scope="session")
def headers():
    return {
        "Content-Type": "application/json"
    }


@pytest.fixture(scope="session")
def auth_headers():
    credentials = f"{settings.auth_username}:{settings.password}"  
    encoded_credentials = base64.b64encode(credentials.encode()).decode()
    return {
        "Content-Type": "application/json",
        "Authorization": f"Basic {encoded_credentials}"
    }


@pytest.fixture(scope="session")
def created_booking(booking_client, valid_booking_payload, headers):
    payload = valid_booking_payload.model_dump()
    response = booking_client.create_booking(payload, headers=headers)
    data = response.json()
    yield data
    auth_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Basic {base64.b64encode(f'{settings.auth_username}:{settings.password}'.encode()).decode()}"  
    }
    booking_client.delete_booking(data['bookingid'], auth_headers)
