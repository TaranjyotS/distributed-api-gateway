import time
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import HTMLResponse, RedirectResponse
from sqlalchemy.exc import OperationalError

from app.core.config import get_settings
from app.core.logging import configure_logging
from app.db.session import Base, engine
from app.middleware.request_context import RequestContextMiddleware
from app.api import admin_routes, auth_routes, gateway_routes, health_routes

settings = get_settings()
configure_logging()


def initialize_database(max_attempts: int = 20, delay_seconds: float = 1.5) -> None:
    """Create tables after PostgreSQL is ready.

    Docker Compose starts containers concurrently. This retry loop prevents the
    API process from exiting if PostgreSQL needs a few extra seconds to accept
    connections.
    """
    last_error: Exception | None = None
    for _ in range(max_attempts):
        try:
            Base.metadata.create_all(bind=engine)
            return
        except OperationalError as exc:
            last_error = exc
            time.sleep(delay_seconds)
    raise RuntimeError(f"Database initialization failed: {last_error}")


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title="Distributed API Gateway",
    description="Production-oriented API gateway with service discovery, auth, rate limiting, caching, retries, circuit breaker, and observability.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(RequestContextMiddleware)
app.include_router(health_routes.router)
app.include_router(auth_routes.router)
app.include_router(admin_routes.router)
app.include_router(gateway_routes.router)


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/dashboard")


@app.get("/dashboard", response_class=HTMLResponse, include_in_schema=False)
def dashboard():
    return """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Distributed API Gateway Console</title>
  <style>
    body { font-family: Inter, Arial, sans-serif; margin: 0; background: #0f172a; color: #e5e7eb; }
    header { padding: 28px 40px; background: linear-gradient(135deg, #111827, #1e293b); border-bottom: 1px solid #334155; }
    h1 { margin: 0 0 8px; font-size: 30px; }
    main { padding: 28px 40px; display: grid; gap: 20px; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); }
    section { background: #111827; border: 1px solid #334155; border-radius: 14px; padding: 20px; box-shadow: 0 12px 30px rgba(0,0,0,.25); }
    h2 { margin-top: 0; color: #93c5fd; font-size: 20px; }
    label { display: block; margin-top: 12px; font-size: 13px; color: #cbd5e1; }
    input, select { width: 100%; box-sizing: border-box; margin-top: 6px; padding: 10px; border-radius: 8px; border: 1px solid #475569; background: #020617; color: #e5e7eb; }
    button { margin-top: 14px; padding: 10px 14px; border: 0; border-radius: 8px; background: #2563eb; color: white; cursor: pointer; font-weight: 700; }
    button.secondary { background: #475569; }
    pre { white-space: pre-wrap; word-break: break-word; background: #020617; padding: 14px; border-radius: 8px; border: 1px solid #334155; max-height: 260px; overflow: auto; }
    .links a { color: #93c5fd; margin-right: 14px; }
    .wide { grid-column: 1 / -1; }
  </style>
</head>
<body>
<header>
  <h1>Distributed API Gateway Console</h1>
  <p>Register services, create routes, issue clients/API keys, test gateway proxying, and generate Prometheus metrics.</p>
  <div class="links">
    <a href="/docs">Swagger API Docs</a>
    <a href="/metrics">Gateway Metrics</a>
    <a href="http://localhost:9090" target="_blank">Prometheus</a>
    <a href="http://localhost:3000" target="_blank">Grafana</a>
  </div>
</header>
<main>
  <section>
    <h2>Admin Key</h2>
    <label>X-Admin-Key</label>
    <input id="adminKey" value="dev-admin-key" />
    <button onclick="loadAll()">Load Services / Routes</button>
  </section>

  <section>
    <h2>1. Register Service</h2>
    <label>Name</label><input id="serviceName" value="mock-user-service" />
    <label>Base URL</label><input id="serviceUrl" value="http://mock-user-service:9001" />
    <button onclick="createService()">Create Service</button>
    <pre id="serviceOut"></pre>
  </section>

  <section>
    <h2>2. Create Route</h2>
    <label>Service ID</label><input id="routeServiceId" placeholder="Paste service id or create service first" />
    <label>Path Prefix</label><input id="pathPrefix" value="/users" />
    <label>Upstream Path Prefix</label><input id="upstreamPathPrefix" value="/users" />
    <label>Auth Required</label><select id="authRequired"><option value="true">true</option><option value="false">false</option></select>
    <label>Cache Enabled</label><select id="cacheEnabled"><option value="true">true</option><option value="false">false</option></select>
    <button onclick="createRoute()">Create Route</button>
    <pre id="routeOut"></pre>
  </section>

  <section>
    <h2>3. Create Client + API Key</h2>
    <label>Client Name</label><input id="clientName" value="demo-client" />
    <button onclick="createClientAndKey()">Create Client and API Key</button>
    <pre id="clientOut"></pre>
  </section>

  <section>
    <h2>4. Test Gateway</h2>
    <label>Gateway Path</label><input id="gatewayPath" value="/gateway/users" />
    <label>API Key Optional</label><input id="apiKey" placeholder="Only needed when auth_required=true" />
    <button onclick="testGateway()">Send GET Request</button>
    <pre id="gatewayOut"></pre>
  </section>

  <section class="wide">
    <h2>Current Configuration</h2>
    <button class="secondary" onclick="loadAll()">Refresh</button>
    <pre id="configOut"></pre>
  </section>
</main>
<script>
const headers = () => ({"Content-Type":"application/json", "X-Admin-Key": document.getElementById("adminKey").value});
const show = (id, data) => document.getElementById(id).textContent = typeof data === "string" ? data : JSON.stringify(data, null, 2);
async function request(url, options={}) {
  const res = await fetch(url, options);
  const text = await res.text();
  try { return {status: res.status, body: JSON.parse(text)}; } catch { return {status: res.status, body: text}; }
}
async function createService() {
  const payload = {name: serviceName.value, base_url: serviceUrl.value, health_check_path: "/health"};
  const data = await request('/admin/services', {method:'POST', headers: headers(), body: JSON.stringify(payload)});
  show('serviceOut', data);
  if (data.body && data.body.id) routeServiceId.value = data.body.id;
  loadAll();
}
async function createRoute() {
  const payload = {service_id: routeServiceId.value, path_prefix: pathPrefix.value, upstream_path_prefix: upstreamPathPrefix.value, method: "ANY", auth_required: authRequired.value === 'true', cache_enabled: cacheEnabled.value === 'true', cache_ttl_seconds: 30, timeout_seconds: 3, retry_count: 1, circuit_failure_threshold: 3};
  const data = await request('/admin/routes', {method:'POST', headers: headers(), body: JSON.stringify(payload)});
  show('routeOut', data); loadAll();
}
async function createClientAndKey() {
  const client = await request('/admin/clients', {method:'POST', headers: headers(), body: JSON.stringify({name: clientName.value, role: 'consumer'})});
  if (!client.body.id) { show('clientOut', client); return; }
  const key = await request('/admin/api-keys', {method:'POST', headers: headers(), body: JSON.stringify({client_id: client.body.id})});
  if (key.body.api_key) apiKey.value = key.body.api_key;
  show('clientOut', {client, key});
}
async function testGateway() {
  const h = {}; if (apiKey.value) h['X-API-Key'] = apiKey.value;
  const data = await request(gatewayPath.value, {headers: h});
  show('gatewayOut', data);
}
async function loadAll() {
  const services = await request('/admin/services', {headers: headers()});
  const routes = await request('/admin/routes', {headers: headers()});
  show('configOut', {services, routes});
}
loadAll();
</script>
</body>
</html>
    """
