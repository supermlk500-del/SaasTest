import allure
from datetime import datetime
from apis.order_api import OrderApi
from utils.read_file import read_yaml

@allure.epic("织慧通")
@allure.feature("订单管理")
@allure.story("订单明细")
@allure.title("创建订单明细")
def test_06_order_item(login_token):
    api = OrderApi()
    order_case = read_yaml("order_data.yaml")["order_data"][0]
    item_case = read_yaml("order_item_data.yaml")["order_item_data"][0]
    token = login_token["token"]

    order_data = {
        "orderNo": f"{order_case['orderNoPrefix']}-{datetime.now().strftime('%Y%m%d%H%M%S%f')}",
        "customerName": order_case["customerName"],
        "orderDate": order_case["orderDate"],
        "deliveryDate": order_case["deliveryDate"],
        "priority": order_case["priority"],
        "status": order_case["status"],
        "remark": order_case["remark"],
    }
    item_data = {
        "productCode": item_case["productCode"],
        "productName": item_case["productName"],
        "specification": item_case["specification"],
        "color": item_case["color"],
        "quantity": item_case["quantity"],
        "unit": item_case["unit"],
        "requiredWidth": item_case["requiredWidth"],
        "requiredWeight": item_case["requiredWeight"],
        "remark": item_case["remark"],
    }
    order_response = api.create_order(token,order_data)
    order_result = order_response.json()
    assert order_response.status_code == 200
    assert order_result["code"] == 200
    order_id = order_result["data"]["orderId"]
    item_response = api.create_order_item(
        token=token,
        order_id=order_id,
        order_data=item_data,
    )
    item_result = item_response.json()
    assert item_response.status_code == item_case["expect_http_code"]
    assert item_result["code"] == item_case["expect_code"]
    assert item_result["msg"] == item_case["expect_msg"]
    assert item_result["data"]["orderItemId"]



