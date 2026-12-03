import pytest
import requests
from api_client import JsonPlaceholderAPI

api = JsonPlaceholderAPI()

@pytest.mark.parametrize("post_id, expected_code", [
    (1, 200),
    (9999, 404),
    ("abc", 404)
])
def test_get_posts_with_params(post_id, expected_code):
    resp = api.get_post(post_id)
    assert resp.status_code == expected_code

def test_add_post():
    body = {
        "title": "API test",
        "body": "created by python script",
        "userId": 1
    }
    resp = api.create_post(body)
    assert resp.status_code == 201
    data = resp.json()
    assert data.get("title") == "API test"

def test_secret_access():
    # 1. С хорошим токеном (200)
    resp_ok = api.get_secret_info("my_super_secret_token")
    print(f"\nС токеном: {resp_ok.status_code}")
    assert resp_ok.status_code == 200
    
    # 2. БЕЗ токена (должен быть 401)
    resp_bad = api.get_secret_info() # Ничего не передаем
    print(f"Без токена: {resp_bad.status_code}")
    assert resp_bad.status_code == 401
    
    print(f"С плохим токеном: {resp_bad.status_code}")
    assert resp_bad.status_code == 401