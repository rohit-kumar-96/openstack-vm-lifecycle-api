from fastapi import FastAPI

from app.api.vm import router

app = FastAPI(
    title="OpenStack VM Lifecycle API",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "OpenStack VM Lifecycle API"
    }


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "openstack-vm-lifecycle-api",
        "version": "1.0.0"
    }