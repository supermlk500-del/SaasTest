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
        allure_result = 1


    if pytest_result != 0:
        return pytest_result

    return allure_result


if __name__ == "__main__":
    sys.exit(main())