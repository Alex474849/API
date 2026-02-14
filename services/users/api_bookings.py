import allure
import requests

from utils.helper import Helper
from services.users.endpoints import Endpoints
from services.users.payloads import Payloads
from config.headers import Headers
from services.users.models.user_model import BookModel


class BookAPI(Helper):

    def __init__(self):
        super().__init__()
        self.payloads = Payloads()
        self.endpoints = Endpoints()
        self.headers = Headers()

    def create_book(self):
        response = requests.post(
            url= self.endpoints.create_book,
            headers= self.headers.basic,
            json= self.payloads.bookings
        )
        assert response.status_code == 200, response.json()
        self.attach_response(response.json())
        model = BookModel(**response.json())
        return model

