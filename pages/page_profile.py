import requests

from data.data_url import Url


class ProfilePage:
    @staticmethod
    def get_user(access_token: str):
        return requests.get(Url.USER_URL, headers={"Authorization": access_token})

    @staticmethod
    def update_user(user_data: dict, access_token: str = None):
        headers = {"Authorization": access_token} if access_token else {}
        return requests.patch(Url.USER_URL, json=user_data, headers=headers)

    @staticmethod
    def delete_user(access_token: str):
        return requests.delete(Url.USER_URL, headers={"Authorization": access_token})
