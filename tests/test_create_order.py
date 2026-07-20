import allure

from data.order_data import OrderData
from helpers.new_user_data_generate import GenerateUserData
from pages import OrderPage, RegistrationPage


@allure.epic("Stellar Burgers API")
@allure.feature("Order creation")
class TestCreateOrder:

    @allure.title("Can create an order with authorization")
    def test_create_order_with_authorization(self, user_cleanup, ingredient_ids):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        access_token = register_response.json()["accessToken"]
        user_cleanup.append(access_token)

        order_data = OrderData(ingredients=ingredient_ids)
        response = OrderPage.create_order(order_data.to_dict(), access_token=access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Can create an order without authorization")
    def test_create_order_without_authorization(self, ingredient_ids):
        # Verified against the live API: unlike what the docs state ("only
        # authorized users can place orders"), guest order creation actually
        # succeeds with 200/success=true.
        order_data = OrderData(ingredients=ingredient_ids)

        response = OrderPage.create_order(order_data.to_dict())
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "number" in body["order"]

    @allure.title("Can create an order with ingredients")
    def test_create_order_with_ingredients(self, user_cleanup, ingredient_ids):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        access_token = register_response.json()["accessToken"]
        user_cleanup.append(access_token)

        order_data = OrderData(ingredients=ingredient_ids)
        response = OrderPage.create_order(order_data.to_dict(), access_token=access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert "name" in body

    @allure.title("Cannot create an order without ingredients")
    def test_create_order_without_ingredients(self):
        response = OrderPage.create_order({"ingredients": []})

        assert response.status_code == 400
        assert response.json() == {
            "success": False,
            "message": "Ingredient ids must be provided",
        }

    @allure.title("Cannot create an order with an invalid ingredient hash")
    def test_create_order_with_invalid_ingredient_hash(self):
        response = OrderPage.create_order({"ingredients": ["invalidhash123"]})

        # The API returns a bare 500 Internal Server Error (no JSON body)
        # for a malformed ingredient hash, per the live API and docs.
        assert response.status_code == 500
