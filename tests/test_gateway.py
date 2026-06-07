import respx
from httpx import Response


def setup_gateway(client, auth_required=True, cache_enabled=False):
    headers = {"x-admin-key":"test-admin"}
    service = client.post("/admin/services", headers=headers, json={"name":"users","base_url":"http://users.internal","health_check_path":"/health"}).json()
    client.post("/admin/routes", headers=headers, json={"service_id":service["id"],"path_prefix":"/users","method":"GET","auth_required":auth_required,"cache_enabled":cache_enabled,"retry_count":1})
    consumer = client.post("/admin/clients", headers=headers, json={"name":"demo","role":"consumer"}).json()
    key = client.post("/admin/api-keys", headers=headers, json={"client_id":consumer["id"]}).json()["api_key"]
    return key


@respx.mock
def test_gateway_proxies_authenticated_request(client):
    key = setup_gateway(client)
    respx.get("http://users.internal/profile").mock(return_value=Response(200, json={"ok": True}))
    response = client.get("/gateway/users/profile", headers={"x-api-key": key})
    assert response.status_code == 200
    assert response.json() == {"ok": True}


def test_gateway_rejects_missing_auth(client):
    setup_gateway(client, auth_required=True)
    response = client.get("/gateway/users/profile")
    assert response.status_code == 401


@respx.mock
def test_gateway_allows_public_route(client):
    setup_gateway(client, auth_required=False)
    respx.get("http://users.internal/profile").mock(return_value=Response(200, json={"public": True}))
    response = client.get("/gateway/users/profile")
    assert response.status_code == 200
    assert response.json() == {"public": True}
