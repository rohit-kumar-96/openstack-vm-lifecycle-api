# Senior Platform Engineer OpenStack Assessment

## Objective

Build a proof-of-concept REST API for OpenStack VM lifecycle operations that demonstrates API design, Python engineering, DevOps awareness, documentation, and pragmatic timeboxed delivery.

## Delivered Scope

Implemented lifecycle operations:

* Create VM
* List VMs
* Get VM details
* Start VM
* Stop VM
* Reboot VM
* Delete VM

The project includes a working FastAPI prototype, mock runtime, OpenStack provider integration boundary, automated tests, Docker support, README, architecture notes, and backlog.

## Design Summary

The service is split into four layers:

* FastAPI app and routers for HTTP concerns
* Pydantic schemas for API contracts
* Service layer for lifecycle orchestration and logging
* Provider layer for mock and OpenStack implementations

This structure keeps route handlers small, makes behavior easy to test, and allows the backing provider to change without rewriting the REST API.

## OpenStack Integration Approach

The default provider is `mock`, which allows the reviewer to run the full prototype locally without OpenStack credentials.

The `OpenStackProvider` uses `openstacksdk` and maps lifecycle methods to compute operations such as create, delete, start, stop, and reboot. In a production deployment, credentials would be supplied through normal OpenStack environment variables or `clouds.yaml`.

## Operational Considerations

For a production service, VM lifecycle operations should be asynchronous because OpenStack actions can take time and may fail after request acceptance. A production version would likely return job IDs, persist operation state, and expose a job status endpoint.

Security is intentionally out of scope for the proof-of-concept, but the backlog includes authentication, RBAC, tenant isolation, audit logging, and observability.

## How To Validate

Run locally:

```powershell
.venv\Scripts\activate
uvicorn app.main:app --reload
```

Run tests:

```powershell
pytest
```

Run with Docker:

```powershell
docker compose up --build
```

## Timebox Tradeoffs

Completed within the proof-of-concept scope:

* Working lifecycle API
* Local mock behavior
* OpenStack integration boundary
* Automated tests
* Docker runtime
* Documentation and backlog

Deferred beyond the timebox:

* Authentication and authorization
* Persistent database
* Async job model
* Full OpenStack integration test environment
* CI/CD pipeline
* Production observability stack
