import requests
from config.config import BASE_URL,DEFAULT_HEADERS

class HttpClient:
    def __init__(self):
        self.session = requests.Session()
    def request(self,method,path,json = None,headers = None,**kwargs):
        request_headers = DEFAULT_HEADERS.copy()
        if headers:
            request_headers.update(headers)
        url = BASE_URL + path
        return self.session.request(
            method=method.upper(),
            url=url,
            json=json,
            headers=request_headers,
            **kwargs
        )