import allure
from apis.batch_api import BatchApi

@allure.epic("织慧通")
@allure.feature("查询模块")
@allure.story("管理员")
@allure.title("查询")
def test_03_batch(login_token):
    token = login_token["token"]
    batch = BatchApi()
    response = batch.list_batches(token)
    assert response.status_code == 200
    assert response.json()["msg"] == "success"