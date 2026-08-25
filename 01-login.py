
import requests

base_url = "http://127.0.0.1:8080/auth/login"

headers = {"Content-Type": "application/json"}
data = {"username": "admin", "password": "admin123"}

response = requests.request("POST", base_url, headers=headers, json=data)

res = response.json()
print(res)
assert res['code'] == 200
assert res['msg'] == "success"
