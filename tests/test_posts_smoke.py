from src import api_client


def test_get_posts_returns_list():
    response = api_client.get_posts()
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_post_has_expected_fields():
    response = api_client.get_post(1)
    assert response.status_code == 200
    data = response.json()
    for key in ["userId", "id", "title", "body"]:
        assert key in data
