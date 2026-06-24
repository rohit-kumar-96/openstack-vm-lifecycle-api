from fastapi import APIRouter, HTTPException

from app.schemas.vm import CreateVMRequest, VMResponse
from app.services.openstack_service import OpenStackService

router = APIRouter(
    prefix="/api/v1/vms",
    tags=["VM Lifecycle"]
)

service = OpenStackService()


@router.post("")
def create_vm(request: CreateVMRequest) -> VMResponse:
    return service.create_vm(request)


@router.get("")
def list_vms() -> list[VMResponse]:
    return service.list_vms()


@router.get("/{vm_id}")
def get_vm(vm_id: str) -> VMResponse:

    vm = service.get_vm(vm_id)

    if not vm:
        raise HTTPException(
            status_code=404,
            detail="VM not found"
        )

    return vm


@router.post("/{vm_id}/start")
def start_vm(vm_id: str) -> VMResponse:
    vm = service.start_vm(vm_id)
    if not vm:
        raise HTTPException(
            status_code=404,
            detail="VM not found"
        )

    return vm


@router.post("/{vm_id}/stop")
def stop_vm(vm_id: str) -> VMResponse:
    vm = service.stop_vm(vm_id)
    if not vm:
        raise HTTPException(
            status_code=404,
            detail="VM not found"
        )

    return vm


@router.post("/{vm_id}/reboot")
def reboot_vm(vm_id: str) -> VMResponse:
    vm = service.reboot_vm(vm_id)
    if not vm:
        raise HTTPException(
            status_code=404,
            detail="VM not found"
        )

    return vm


@router.delete("/{vm_id}")
def delete_vm(vm_id: str):

    vm = service.delete_vm(vm_id)

    if not vm:
        raise HTTPException(
            status_code=404,
            detail="VM not found"
        )

    return {"message": "VM deleted"}
