from core.http_client import HttpClient

class ProcessRouteApi:
    def __init__(self):
        self.client = HttpClient()
    def process_route(self, token,params):
        headers = {
            "Authorization": "Bearer " + token,
        }
        return self.client.request(
            method="GET",
            path="/api/process-routes",
            headers=headers,
            params = params
        )
