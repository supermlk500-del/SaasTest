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


batch_response = requests.request(
    method="GET",
    url = base_url + "api/batches/resource-pool",
    headers = {
        "Authorization": "Bearer " + token
    }
)
batch_result = batch_response.json()
print(batch_result)