import allure
import pytest

from helpers.new_field_value_generate import GenerateFieldValue
from helpers.new_user_data_generate import GenerateUserData
from pages import ProfilePage, RegistrationPage


@allure.epic("Stellar Burgers API")
@allure.feature("User data update")
class TestChangeUserData:

    @pytest.mark.parametrize("field", ["email", "name"])
    @allure.title("Can change a field with authorization")
    def test_change_field_with_authorization(self, user_cleanup, field):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        access_token = register_response.json()["accessToken"]
        user_cleanup.append(access_token)

        new_value = GenerateFieldValue.generate_new_value(field)
        response = ProfilePage.update_user({field: new_value}, access_token=access_token)

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"][field] == new_value

    @allure.title("Can change password with authorization")
    def test_change_password_with_authorization(self, user_cleanup):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        access_token = register_response.json()["accessToken"]
        user_cleanup.append(access_token)

        new_value = GenerateFieldValue.generate_new_value("password")
        response = ProfilePage.update_user({"password": new_value}, access_token=access_token)

        assert response.status_code == 200
        assert response.json()["success"] is True

    @pytest.mark.parametrize("field", ["email", "name", "password"])
    @allure.title("Cannot change a field without authorization")
    def test_change_field_without_authorization(self, field):
        new_value = GenerateFieldValue.generate_new_value(field)

        response = ProfilePage.update_user({field: new_value})

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "You should be authorised",
        }
