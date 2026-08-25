import pytest
from utils.read_file import read_yaml
from apis.auth_api import AuthApi


@pytest.fixture(scope="session")
def login_token():
    api = AuthApi()
    case = read_yaml("login.yaml")["login_data"][0]
    response = api.login(
        username=case["username"],
        password=case["password"],
    )
    result = response.json()
    token = result["data"]["token"]
    # token = result.get("data", {}).get("token")
    print(token)

    if not token:
        pytest.fail(f"登录前置失败，响应结果：{result}")

    return {
        "case": case,
        "response": response,
        "result": result,
        "token": token,
    }

