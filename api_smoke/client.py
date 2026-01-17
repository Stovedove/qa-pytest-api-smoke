import requests


def get(url, timeout):
    return requests.get(url, timeout=timeout)
