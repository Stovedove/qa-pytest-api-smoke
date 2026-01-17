from .client import get


def check_posts_list(base_url, timeout):
    response = get(f"{base_url}/posts", timeout)
    ok = response.status_code == 200 and isinstance(response.json(), list)
    return {
        "name": "posts_list",
        "ok": ok,
        "status": response.status_code,
    }


def check_users_list(base_url, timeout):
    response = get(f"{base_url}/users", timeout)
    ok = response.status_code == 200 and isinstance(response.json(), list)
    return {
        "name": "users_list",
        "ok": ok,
        "status": response.status_code,
    }


def check_post_fields(base_url, timeout, post_id=1):
    response = get(f"{base_url}/posts/{post_id}", timeout)
    data = response.json()
    keys = {"userId", "id", "title", "body"}
    ok = response.status_code == 200 and keys.issubset(data.keys())
    return {
        "name": "post_fields",
        "ok": ok,
        "status": response.status_code,
    }


def check_post_not_found(base_url, timeout):
    response = get(f"{base_url}/posts/0", timeout)
    ok = response.status_code == 404
    return {
        "name": "post_not_found",
        "ok": ok,
        "status": response.status_code,
    }
