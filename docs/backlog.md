# Roadmap / Backlog

This backlog captures work intentionally left outside the 2-4 hour proof-of-concept timebox.

## Priority 1

* Add authentication using OAuth2/JWT or API keys.
* Add authorization with RBAC, project/tenant isolation, and policy checks.
* Add request correlation IDs and structured JSON logging.
* Convert long-running lifecycle operations into asynchronous jobs with status tracking.
* Add integration tests with a real or dev OpenStack environment.

## Priority 2

* Add idempotency support for create/start/stop/reboot/delete requests.
* Add retry and timeout handling for OpenStack API calls.
* Add pagination and filtering for list operations.
* Add richer VM metadata fields, including availability zone, addresses, created timestamp, and fault details.
* Add CI pipeline for linting, tests, container build, and security scanning.

## Priority 3

* Publish Helm chart and Kubernetes deployment manifests.
* Add Prometheus metrics and OpenTelemetry traces.
* Add Terraform examples for deployment dependencies.
* Add rate limiting and circuit breaker protection.
* Add event/audit history for each VM lifecycle operation.
