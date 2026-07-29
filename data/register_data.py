class RegisterData:
    def __init__(self, email, password, name):
        self.email = email
        self.password = password
        self.name = name

    def to_dict(self):
        return {
            "email": self.email,
            "password": self.password,
            "name": self.name,
        }
