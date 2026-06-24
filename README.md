# OpenStack VM Lifecycle API

Proof-of-concept REST API for managing OpenStack virtual machine lifecycle operations.

This repository is structured as a small production-style service: API layer, service layer, provider abstraction, mock provider for local development, OpenStack provider stub using `openstacksdk`, automated tests, Docker support, and submission documentation.

## Features

Lifecycle endpoints:

* Create a VM
* List VMs
* Get VM details
* Start a VM
* Stop a VM
* Reboot a VM
* Delete a VM

Engineering coverage:

* FastAPI request validation and OpenAPI documentation
* Pydantic request/response schemas
* Provider abstraction for mock and OpenStack implementations
* Unit/API tests with isolated in-memory state
* Docker and Docker Compose runtime
* Architecture notes and timeboxed backlog

## Project Structure

```text
app/
  api/                  FastAPI routers
  providers/            VM provider interface and implementations
  schemas/              Pydantic API models
  services/             Business/service orchestration
docs/
  architecture.md       Architecture and design choices
  backlog.md            Roadmap beyond the timebox
tests/                  API tests
Dockerfile              Container image
docker-compose.yml      Local container runtime
senior-platform-engineer-openstack.md
                        Assessment write-up
```

## Architecture

```text
Client
  |
  v
FastAPI REST API
  |
  v
OpenStackService
  |
  v
VMProvider interface
  |
  +-- MockProvider       local development and tests
  +-- OpenStackProvider  openstacksdk integration path
```

The API is intentionally provider-driven. Route handlers validate HTTP input and map errors, the service layer owns lifecycle orchestration, and providers translate lifecycle commands to the backing platform.

## API Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/health` | Health check |
| `POST` | `/api/v1/vms` | Create VM |
| `GET` | `/api/v1/vms` | List VMs |
| `GET` | `/api/v1/vms/{vm_id}` | Get VM details |
| `POST` | `/api/v1/vms/{vm_id}/start` | Start VM |
| `POST` | `/api/v1/vms/{vm_id}/stop` | Stop VM |
| `POST` | `/api/v1/vms/{vm_id}/reboot` | Reboot VM |
| `DELETE` | `/api/v1/vms/{vm_id}` | Delete VM |

## Request Example

```bash
curl -X POST http://localhost:8000/api/v1/vms \
  -H "Content-Type: application/json" \
  -d '{
    "name": "demo-vm",
    "image_id": "ubuntu-22.04",
    "flavor_id": "m1.small",
    "network_id": "private-net"
  }'
```

Example response:

```json
{
  "id": "5f070401-03b0-4ae1-a2d8-c8562f67a5d7",
  "name": "demo-vm",
  "status": "ACTIVE",
  "image_id": "ubuntu-22.04",
  "flavor_id": "m1.small",
  "network_id": "private-net"
}
```

## Local Development

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the API:

```powershell
uvicorn app.main:app --reload
```

Open:

* Swagger UI: http://localhost:8000/docs
* OpenAPI schema: http://localhost:8000/openapi.json
* Health check: http://localhost:8000/health

## Configuration

| Variable | Default | Description |
| --- | --- | --- |
| `PROVIDER` | `mock` | Use `mock` for local in-memory lifecycle operations or `openstack` for `openstacksdk` integration |
| `LOG_LEVEL` | `INFO` | Python logging level |

The mock provider is the default so the project is runnable without an OpenStack tenant. The OpenStack provider demonstrates the integration boundary and uses `openstack.connect()`, which can be configured through standard OpenStack environment variables or clouds.yaml.

## Testing

Run:

```powershell
pytest
```

Current coverage includes create, list, get, start, stop, reboot, delete, validation, and missing-resource behavior.

## Docker

Run with Docker Compose:

```powershell
docker compose up --build
```

The API will be available at http://localhost:8000.

## Assumptions

* Authentication and authorization are out of scope for this proof-of-concept.
* VM operations are synchronous in the mock provider.
* The mock provider stores data in process memory and is reset between tests.
* Production OpenStack operations would need stronger async job handling, RBAC, tenant scoping, retries, audit logs, and observability.

## Additional Documentation

* [Architecture](docs/architecture.md)
* [Backlog](docs/backlog.md)
* [Assessment write-up](senior-platform-engineer-openstack.md)
