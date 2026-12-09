from uuid import uuid4

import requests

from config import API_URL


def create_user() -> dict:
    """Создаёт тестового пользователя через API и возвращает его данные."""
    user = {
        "email": f"qa_ui_{uuid4().hex[:10]}@example.com",
        "password": "password123",
        "name": "QA UI",
    }
    response = requests.post(
        f"{API_URL}/auth/register",
        json=user,
        timeout=30,
    )
    response.raise_for_status()
    user["access_token"] = response.json()["accessToken"]
    return user


def delete_user(access_token: str) -> None:
    """Удаляет тестового пользователя через API."""
    requests.delete(
        f"{API_URL}/auth/user",
        headers={"Authorization": access_token},
        timeout=30,
    )
