import requests 
from source.settings import settings

class BookingClient:
    def __init__(self, base_url):
        self.base_url = base_url
        
    def create_booking(self, data: dict , headers: dict ) -> requests.Response:
        return requests.post(url=f"{self.base_url}/booking", json=data, headers=headers)
        
    def delete_booking(self, booking_id : int , headers: dict ) -> requests.Response:
        return requests.delete(url=f"{self.base_url}/booking/{booking_id}", headers=headers)
    
    def get_token(self, username: str, password: str) -> requests.Response:
        return requests.post(url=f"{self.base_url}/auth", json={"username": settings.username, "password": settings.password})
    
    
    def update_booking(self,booking_id, headers: dict, data: dict ) -> requests.Response:
        return requests.put(url=f"{self.base_url}/booking/{booking_id}",headers=headers, json=data)