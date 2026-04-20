import requests
import time
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def measure_response_time(url):
    start = time.time()
    response = requests.get(url)
    elapsed = (time.time() - start) * 1000
    return response, elapsed

def test_posts_response_time_under_1500ms():
    _, elapsed = measure_response_time(f"{BASE_URL}/posts")
    assert elapsed < 1500, f"Response too slow: {elapsed:.0f}ms"

def test_single_post_response_time_under_1000ms():
    _, elapsed = measure_response_time(f"{BASE_URL}/posts/1")
    assert elapsed < 1000, f"Response too slow: {elapsed:.0f}ms"

def test_users_response_time_under_1500ms():
    _, elapsed = measure_response_time(f"{BASE_URL}/users")
    assert elapsed < 1500, f"Response too slow: {elapsed:.0f}ms"

@pytest.mark.parametrize("endpoint", ["/posts", "/users", "/comments"])
def test_all_endpoints_respond_under_2000ms(endpoint):
    _, elapsed = measure_response_time(f"{BASE_URL}{endpoint}")
    assert elapsed < 2000, f"{endpoint} too slow: {elapsed:.0f}ms"
