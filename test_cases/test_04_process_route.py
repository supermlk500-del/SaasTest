import allure
from apis.process_route_api import ProcessRouteApi


@allure.epic("织慧通")
@allure.feature("认证管理")
@allure.story("当前用户")
@allure.title("查询当前用户")
def test_04_process_route(login_token):
    token = login_token["token"]
    params = {
        "pageNum": 1,
        "pageSize": 10,
        "isActive": 1
    }
    process_route_api = ProcessRouteApi()
    result = process_route_api.process_route(token,params)
    assert result.status_code == 200
    assert result.json()["msg"] == "success"
