from core.http_client import HttpClient

class BatchApi:
    def __init__(self):
        self.client = HttpClient()
    def list_batches(self,token):
        headers={
            "Authorization": "Bearer " + token
        }
        return self.client.request(
            "get",
            "/api/batches/resource-pool",
            headers=headers
        )