import requests

from data.data_url import Url


class OrderPage:
    @staticmethod
    def create_order(order_data: dict, access_token: str = None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.post(Url.ORDER_URL, json=order_data, headers=headers)

    @staticmethod
    def get_orders(access_token: str = None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.get(Url.ORDER_URL, headers=headers)
