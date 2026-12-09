import os

BASE_URL = os.getenv(
    "STELLAR_BURGERS_URL",
    "https://stellarburgers.education-services.ru",
).rstrip("/")
API_URL = f"{BASE_URL}/api"

HEADLESS = os.getenv("HEADLESS", "true").lower() not in {"0", "false", "no"}
DEFAULT_TIMEOUT = 15
