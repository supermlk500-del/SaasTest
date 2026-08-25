import allure
from datetime import datetime
from apis.order_api import OrderApi
from utils.read_file import read_yaml

@allure.epic("织慧通")
@allure.feature("订单管理")
@allure.story("创建订单")
@allure.title("创建自动化测试订单")
def test_05_order(login_token):
    case = read_yaml("order_data.yaml")["order_data"][0]
    order_data = {
        "orderNo": f"{case['orderNoPrefix']}-{datetime.now().strftime('%Y%m%d%H%M%S%f')}",
        "customerName": case["customerName"],
        "orderDate": case["orderDate"],
        "deliveryDate": case["deliveryDate"],
        "priority": case["priority"],
        "status": case["status"],
        "remark": case["remark"],
    }
    api = OrderApi()
    response = api.create_order(
        token=login_token["token"],
        order_data=order_data
    )
    result = response.json()
    assert response.status_code == case["expect_http_code"]
    assert result["code"] == case["expect_code"]
    assert result["msg"] == case["expect_msg"]

    order_id = result["data"]["orderId"]
    assert order_id
