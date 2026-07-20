import random


class GenerateFieldValue:
    @staticmethod
    def generate_new_value(field):
        if field == "email":
            return f"updated_{random.randint(1, 100000)}@example.com"
        if field == "name":
            return "Updated Name"
        return "updatedPassword123"
