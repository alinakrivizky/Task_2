import allure

from data.login_data import LoginData
from helpers.new_user_data_generate import GenerateUserData
from pages import LoginPage, RegistrationPage


@allure.epic("Stellar Burgers API")
@allure.feature("User login")
class TestLogin:

    @allure.title("Can log in as an existing user")
    def test_login_existing_user(self, user_cleanup):
        user_data = GenerateUserData.generate_register_data()
        register_response = RegistrationPage.register(user_data.to_dict())
        user_cleanup.append(register_response.json()["accessToken"])

        login_data = LoginData(email=user_data.email, password=user_data.password)
        response = LoginPage.login(login_data.to_dict())

        assert response.status_code == 200
        assert response.json()["success"] is True
        assert response.json()["user"]["email"] == user_data.email
        assert response.json()["user"]["name"] == user_data.name
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title("Cannot log in with an incorrect login and password")
    def test_login_with_invalid_credentials(self):
        login_data = LoginData(email="nonexistent_user@example.com", password="wrongpassword")

        response = LoginPage.login(login_data.to_dict())

        assert response.status_code == 401
        assert response.json() == {
            "success": False,
            "message": "email or password are incorrect",
        }
