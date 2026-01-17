from api_smoke import checks


def test_posts_list_ok():
    result = checks.check_posts_list("https://jsonplaceholder.typicode.com", 5)
    assert result["ok"] is True


def test_users_list_ok():
    result = checks.check_users_list("https://jsonplaceholder.typicode.com", 5)
    assert result["ok"] is True


def test_post_fields_ok():
    result = checks.check_post_fields("https://jsonplaceholder.typicode.com", 5, 1)
    assert result["ok"] is True


def test_post_not_found_ok():
    result = checks.check_post_not_found("https://jsonplaceholder.typicode.com", 5)
    assert result["ok"] is True
