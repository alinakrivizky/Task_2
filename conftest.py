import pytest
import requests

from data.data_url import Url
from pages import ProfilePage


@pytest.fixture
def user_cleanup():
    tokens = []

    yield tokens

    for token in tokens:
        ProfilePage.delete_user(token)


@pytest.fixture
def ingredient_ids():
    response = requests.get(Url.INGREDIENTS_URL)
    ingredients = response.json()["data"]

    bun_id = next(i["_id"] for i in ingredients if i["type"] == "bun")
    filling_id = next(i["_id"] for i in ingredients if i["type"] != "bun")

    return [bun_id, filling_id]
