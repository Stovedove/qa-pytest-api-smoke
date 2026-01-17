from src import api_client


def test_get_post_not_found():
    response = api_client.get_post(0)
    assert response.status_code == 404
