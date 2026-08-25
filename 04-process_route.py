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


process_route_response = requests.request(
    method="GET",
    url = base_url + "api/process-routes",
    headers = {
        "Authorization": "Bearer " + token
    },
    params={
        "pageNum": 1,
        "pageSize": 10,
        "isActive": 1
    }
)

process_route_result = process_route_response.json()
print(process_route_result)