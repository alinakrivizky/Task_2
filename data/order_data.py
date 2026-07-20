class OrderData:
    def __init__(self, ingredients):
        self.ingredients = ingredients

    def to_dict(self):
        return {
            "ingredients": self.ingredients,
        }
