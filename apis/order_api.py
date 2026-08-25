from core.http_client import HttpClient

class OrderApi:
    def __init__(self):
        self.client = HttpClient()
    def create_order(self,token,order_data):
        headers = {
            "Authorization": "Bearer " + token,
        }
        return self.client.request(
            method="POST",
            path="/api/orders",
            headers=headers,
            json=order_data,
        )
    def create_order_item(self,token,order_id,order_data):
        headers = {
            "Authorization": "Bearer " + token,
        }
        return self.client.request(
            method="POST",
            path=f"/api/orders/{order_id}/items",
            headers=headers,
            json=order_data,
        )