import pytest
from utils.api_client import APIClient
@pytest.fixture
def client():
    client = APIClient("simran123")
    client.authenticate()
    return client