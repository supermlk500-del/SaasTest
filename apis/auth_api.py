from core.http_client import HttpClient
class AuthApi:
    def __init__(self):
        self.client = HttpClient()
    def login(self,username,password):
        data = {
            "username": username,
            "password": password
        }
        return self.client.request('post',path = '/auth/login',json = data)
    def me(self,token):
        headers_me = {
            "Authorization": f"Bearer {token}"
        }
        return self.client.request(
            'get',
            path = '/auth/me',
            headers = headers_me
        )