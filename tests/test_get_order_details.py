import allure

from data.order_data import OrderData
from helpers.new_user_data_generate import GenerateUserData
from pages import OrderPage, RegistrationPage


@allure.epic("Stellar Burgers API")
@allure.feature("Get user's orders")
class TestGetUserOrders:

    @allure.title("Authorized user can get their orders")
    def test_get_orders_with_authorization(self, user_cleanup, ingredient_ids):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        access_token = register_response.json()["accessToken"]
        user_cleanup.append(access_token)
        OrderPage.create_order(OrderData(ingredients=ingredient_ids).to_dict(), access_token=access_token)

        response = OrderPage.get_orders(access_token=access_token)
        body = response.json()

        assert response.status_code == 200
        assert body["success"] is True
        assert len(body["orders"]) >= 1

    @allure.title("Unauthorized user cannot get orders")
    def test_get_orders_without_authorization(self):
        response = OrderPage.get_orders()

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
