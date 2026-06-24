# Architecture

## Overview

The OpenStack VM Lifecycle API exposes a REST interface for common VM lifecycle operations while keeping cloud-provider details isolated behind a provider contract.

Supported operations:

* Create VM
* Get VM
* List VMs
* Start VM
* Stop VM
* Reboot VM
* Delete VM

## Component Diagram

```text
Client / API Consumer
        |
        v
FastAPI application
        |
        v
VM router
        |
        v
OpenStackService
        |
        v
VMProvider contract
        |
        +-- MockProvider
        |
        +-- OpenStackProvider
```

## Responsibilities

### API Layer

The API layer owns HTTP routing, request validation, response serialization, and HTTP error mapping. It does not contain provider-specific behavior.

### Service Layer

The service layer is the business boundary for lifecycle operations. It logs requested actions and delegates platform-specific execution to the configured provider.

### Provider Layer

`VMProvider` defines the lifecycle contract. Implementations can target different backends while preserving the same API behavior.

`MockProvider` is used for local development and tests. It stores VM records in memory and simulates state transitions.

`OpenStackProvider` demonstrates how the same operations map to `openstacksdk` compute calls.

## Design Choices

### FastAPI

FastAPI was selected because it provides request validation, OpenAPI generation, concise route definitions, and an excellent local development workflow.

### Pydantic Schemas

Request and response models make the API contract explicit. Validation catches malformed requests before they reach business logic.

### Provider Pattern

The provider pattern keeps OpenStack-specific code out of HTTP handlers. This makes the mock provider simple, keeps tests fast, and leaves a clear path to a production OpenStack implementation.

### Mock-First Runtime

The default runtime uses the mock provider because reviewers can run and test the project without OpenStack credentials. The OpenStack path is still represented through a concrete provider class and `PROVIDER=openstack` configuration.

## Production Considerations

A production version should add:

* Tenant-aware authentication and authorization
* Asynchronous operation tracking for long-running VM actions
* Idempotency keys for create and lifecycle requests
* Structured audit logs for operator actions
* OpenTelemetry metrics and traces
* Retry policies around transient OpenStack API failures
* Persistent state or event storage for lifecycle history
