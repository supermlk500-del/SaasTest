from datetime import datetime
import requests

base_url = "http://127.0.0.1:8080/"
login_response = requests.request(
    method="POST",
    url = base_url + "auth/login",
    headers = {
        "Content-Type": "application/json",

    },
    json = {
        "username": "admin",
        "password": "admin123"
    }
)

login_result = login_response.json()
print(login_result)
token = login_result["data"]["token"]

order_data = {
    "orderNo": f"AUTO-{datetime.now().strftime('%Y%m%d%H%M%S%f')}",
    "customerName": "自动化测试客户",
    "orderDate": "2026-08-25 10:00:00",
    "deliveryDate": "2026-09-01 18:00:00",
    "priority": "NORMAL",
    "status": "NEW",
    "remark": "自动化测试订单"
}

order_response = requests.request(
    method="POST",
    url = base_url + "api/orders",
    headers = {
        "Authorization": "Bearer " + token
    },
    json = order_data
)
order_result = order_response.json()
print("订单结果",order_result)

assert order_response.status_code == 200
assert order_result["code"] == 200
assert order_result["msg"] == "success"
order_id = order_result["data"]["orderId"]
print(order_id)
