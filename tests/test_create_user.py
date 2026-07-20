import allure

from helpers.new_user_data_generate import GenerateUserData
from pages import RegistrationPage


@allure.epic("Stellar Burgers API")
@allure.feature("User registration")
class TestCreateUser:

    @allure.title("Can create a unique user")
    def test_create_unique_user(self, user_cleanup):
        user_data = GenerateUserData.generate_register_data()

        response = RegistrationPage.register(user_data.to_dict())
        body = response.json()
        user_cleanup.append(body.get("accessToken"))

        assert response.status_code == 200
        assert body["success"] is True
        assert body["user"]["email"] == user_data.email
        assert body["user"]["name"] == user_data.name
        assert "accessToken" in body
        assert "refreshToken" in body

    @allure.title("Cannot create a user that is already registered")
    def test_create_already_registered_user(self, user_cleanup):
        user_data = GenerateUserData.generate_register_data()
        first_response = RegistrationPage.register(user_data.to_dict())
        user_cleanup.append(first_response.json()["accessToken"])

        response = RegistrationPage.register(user_data.to_dict())

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "User already exists"}

    @allure.title("Cannot create a user without a required field")
    def test_create_user_without_required_field(self):
        user_data = {"email": "missing_password@example.com", "name": "John Doe"}

        response = RegistrationPage.register(user_data)

        assert response.status_code == 403
        assert response.json() == {
            "success": False,
            "message": "Email, password and name are required fields",
        }
