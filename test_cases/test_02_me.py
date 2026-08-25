import allure
from apis.auth_api import AuthApi


@allure.epic("织慧通")
@allure.feature("认证管理")
@allure.story("当前用户")
@allure.title("查询当前用户")
def test_me(login_token):
    api = AuthApi()
    response = api.me(login_token["token"])
    result = response.json()
    assert response.status_code == 200
    assert result["code"] == 200
    assert result["data"]["user"]["userName"] == "admin"