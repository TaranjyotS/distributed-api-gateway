def test_admin_service_client_and_api_key_creation(client):
    headers = {"x-admin-key": "test-admin"}
    service = client.post("/admin/services", headers=headers, json={"name":"users","base_url":"http://example.com","health_check_path":"/health"})
    assert service.status_code == 201

    route = client.post("/admin/routes", headers=headers, json={"service_id": service.json()["id"], "path_prefix":"/users", "method":"GET", "auth_required": True})
    assert route.status_code == 201

    consumer = client.post("/admin/clients", headers=headers, json={"name":"demo-client","role":"consumer"})
    assert consumer.status_code == 201

    key = client.post("/admin/api-keys", headers=headers, json={"client_id": consumer.json()["id"]})
    assert key.status_code == 201
    assert key.json()["api_key"].startswith("dag_")


def test_admin_requires_key(client):
    response = client.get("/admin/services")
    assert response.status_code == 403


def test_issue_jwt(client):
    response = client.post("/auth/token", headers={"x-admin-key":"test-admin"}, json={"subject":"client-1", "role":"consumer"})
    assert response.status_code == 200
    assert response.json()["access_token"]
