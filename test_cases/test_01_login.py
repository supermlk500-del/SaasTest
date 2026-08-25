import allure

@allure.epic("织慧通")
@allure.feature("认证管理")
@allure.story("用户登录")
@allure.title("管理员登录")
def test_01_login(login_token):
    case = login_token["case"]
    response = login_token["response"]
    result = login_token["result"]
    assert response.status_code == case["expect_http_code"]
    assert result["code"] == 200
    assert result["msg"] == case["expect_msg"]
    assert result["data"]["token"]