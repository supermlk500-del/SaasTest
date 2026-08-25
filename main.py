import sys
import subprocess
import pytest
import shutil


ALLURE_CMD = shutil.which("allure")


def main():

    pytest_result = pytest.main([
        "-vs",
        "test_cases",
        "--alluredir=allure-results",
        "--clean-alluredir",
    ])


    if ALLURE_CMD:

        allure_result = subprocess.run([
            ALLURE_CMD,
            "generate",
            "allure-results",
            "-o",
            "allure-report",
            "--clean",
        ]).returncode

    else:
        print("未找到 Allure 命令")
        # Jenkins 可以通过 Allure 插件直接消费 allure-results；
        # 没有本机 Allure CLI 时，不应该把已经通过的 pytest 判定为失败。
        allure_result = 0


    if pytest_result != 0:
        return pytest_result

    return allure_result


if __name__ == "__main__":
    sys.exit(main())
