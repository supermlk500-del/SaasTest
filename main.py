import sys
import subprocess
import pytest

ALLURE_CMD = r"C:\Users\lhr\scoop\shims\allure.cmd"


def main():
    pytest_result = pytest.main([
        "-vs",
        "test_cases",
        "--alluredir=allure-results",
        "--clean-alluredir",
    ])

    allure_result = subprocess.run([
        "cmd",
        "/c",
        ALLURE_CMD,
        "generate",
        "allure-results",
        "-o",
        "allure-report",
        "--clean",
    ]).returncode

    if pytest_result != 0:
        return pytest_result

    return allure_result


if __name__ == "__main__":
    sys.exit(main())
