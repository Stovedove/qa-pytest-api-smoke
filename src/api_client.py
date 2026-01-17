import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_posts(timeout=5):
    return requests.get(f"{BASE_URL}/posts", timeout=timeout)


def get_post(post_id, timeout=5):
    return requests.get(f"{BASE_URL}/posts/{post_id}", timeout=timeout)
