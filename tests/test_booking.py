from source.constant import BookingData
from models.booking_models import CreateBookingResponse


def test_create_booking(created_booking):
    try:
        parsed = CreateBookingResponse(**created_booking)
    except Exception as e:
        raise AssertionError(f'Структура ответа не соответствует ожидаемой:\n{e}')
    
    assert parsed.booking.bookingdates.checkin == '2026-01-01'
    
    
    assert created_booking['booking']['firstname'] == BookingData.FIRSTNAME.value , ('Error name' f"Response:\n{created_booking}\n" f"Ожидаемое имя:\n{BookingData.FIRSTNAME}")
    assert created_booking['booking']['lastname'] == BookingData.LASTNAME.value , ('Error family' f"Response:\n{created_booking}\n" f"Ожидаемое имя:\n{BookingData.LASTNAME}")
    

def test_update_booking(booking_client, created_booking, auth_headers, valid_booking_payload):
    booking_id = created_booking['bookingid']
    payload = valid_booking_payload.model_dump()  
    payload.update({"firstname": BookingData.UPDATE_FIRSTNAME.value})
    update_response = booking_client.update_booking(booking_id, auth_headers, payload)
    print(update_response.json())
    assert update_response.status_code == 200
    data = update_response.json()
    assert data['firstname'] == BookingData.UPDATE_FIRSTNAME.value
    assert data['lastname'] == BookingData.LASTNAME.value