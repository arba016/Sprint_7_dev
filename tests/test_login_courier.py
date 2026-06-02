import allure
import requests
import random
import string

from data import CREATE_COURIER_URL, LOGIN_COURIER_URL, DELETE_COURIER_URL


class TestLoginCourier:

    def generate_random_string(self, length):
        letters = string.ascii_lowercase
        return "".join(random.choice(letters) for _ in range(length))

    def register_new_courier_and_return_login_password(self):
        login = self.generate_random_string(10)
        password = self.generate_random_string(10)
        first_name = self.generate_random_string(10)
        payload = {"login": login, "password": password, "firstName": first_name}

        response = requests.post(CREATE_COURIER_URL, json=payload)

        if response.status_code == 201:
            return {"login": login, "password": password}

        return {}

    def delete_courier(self, courier_id):
        requests.delete(f"{DELETE_COURIER_URL}/{courier_id}")

    @allure.title("Курьер может авторизоваться")
    def test_login_courier(self):
        payload = self.register_new_courier_and_return_login_password()

        response = requests.post(LOGIN_COURIER_URL, json=payload)

        assert response.status_code == 200
        assert "id" in response.json()

        courier_id = response.json()["id"]
        self.delete_courier(courier_id)

    @allure.title(
        "Пользователь не может авторизоваться если при авторизации не указан login"
    )
    def test_login_without_login(self):
        payload = {"password": "password"}

        response = requests.post(LOGIN_COURIER_URL, json=payload)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для входа",
        }

    def test_login_without_password(self):
        payload = {"login": "ninja"}

        response = requests.post(LOGIN_COURIER_URL, json=payload)

        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для входа",
        }

    def test_login_courier_with_uncorrect_login(self):
        payload = {
            "login": "test9870909",
            "password": "12333",
            "firstName": "first_name",
        }

        response = requests.post(LOGIN_COURIER_URL, json=payload)

        assert response.status_code == 404
        assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}

    def test_login_courier_with_uncorrect_password(self):
        payload = {
            "login": "test9870909",
            "password": "12333",
            "firstName": "first_name",
        }

        response = requests.post(LOGIN_COURIER_URL, json=payload)

        assert response.status_code == 404
        assert response.json() == {"code": 404, "message": "Учетная запись не найдена"}
