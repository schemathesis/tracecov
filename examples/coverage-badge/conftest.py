import pytest
import requests

BASE_URL = "https://example.schemathesis.io"


@pytest.fixture(scope="session")
def tracecov_schema():
    return requests.get(f"{BASE_URL}/openapi.json", timeout=30).json()


@pytest.fixture(scope="session")
def api_client(tracecov_map):
    session = requests.Session()
    if tracecov_map is not None:
        tracecov_map.requests.track_session(session)
    return session


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
