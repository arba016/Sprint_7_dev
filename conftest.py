import pytest
import requests
import random
import string

from data import LOGIN_COURIER_URL, DELETE_COURIER_URL


def generate_random_login():
    return "ninja_" + "".join(random.choices(string.ascii_lowercase, k=10))


def delete_courier(payload):
    login_payload = {
        "login": payload["login"],
        "password": payload["password"],
    }

    login_response = requests.post(LOGIN_COURIER_URL, json=login_payload)

    if login_response.status_code == 200:
        courier_id = login_response.json()["id"]
        requests.delete(f"{DELETE_COURIER_URL}/{courier_id}")


@pytest.fixture
def courier_payload():
    payload = generate_courier_payload()
    yield payload
    delete_courier(payload)
