def test_list_items(api_client, base_url):
    response = api_client.get(f"{base_url}/performance/unbounded-result-set", params={"limit": 5}, timeout=30)
    assert response.status_code == 200
    assert len(response.json()) == 5


def test_reject_zero_limit(api_client, base_url):
    response = api_client.get(f"{base_url}/performance/unbounded-result-set", params={"limit": 0}, timeout=30)
    assert response.status_code == 400


def test_search(api_client, base_url):
    response = api_client.get(
        f"{base_url}/performance/inefficient-algorithm", params={"n": 10, "searchTerm": 3}, timeout=30
    )
    assert response.status_code == 200


def test_get_user(api_client, base_url):
    response = api_client.get(f"{base_url}/response-conformance/missing-field", timeout=30)
    assert response.status_code == 200
