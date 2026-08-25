import os


BASE_URL = os.getenv("SAAS_BASE_URL", "http://127.0.0.1:8080").rstrip("/")

DEFAULT_HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}
