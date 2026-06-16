import requests
import urllib3
import pytest

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

@pytest.fixture
def api():
    session = requests.Session()
    session.verify = False
    session.base_url = "https://jsonplaceholder.typicode.com"
    return session