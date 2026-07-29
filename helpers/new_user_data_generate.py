import random

from data.register_data import RegisterData


class GenerateUserData:
    @staticmethod
    def generate_register_data():
        return RegisterData(
            email=f"test{random.randint(1, 100000)}@example.com",
            password="password",
            name="John Doe",
        )
