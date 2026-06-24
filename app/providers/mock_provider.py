import uuid

from app.providers.vm_provider import VMProvider
from app.schemas.vm import CreateVMRequest, VMResponse, VMStatus

VM_STORE = {}


class MockProvider(VMProvider):

    def create_vm(self, request: CreateVMRequest) -> VMResponse:

        vm_id = str(uuid.uuid4())

        vm = VMResponse(
            id=vm_id,
            name=request.name,
            status=VMStatus.active,
            image_id=request.image_id,
            flavor_id=request.flavor_id,
            network_id=request.network_id,
        )

        VM_STORE[vm_id] = vm

        return vm

    def get_vm(self, vm_id: str) -> VMResponse | None:
        return VM_STORE.get(vm_id)

    def list_vms(self) -> list[VMResponse]:
        return list(VM_STORE.values())

    def delete_vm(self, vm_id: str) -> VMResponse | None:
        return VM_STORE.pop(vm_id, None)

    def start_vm(self, vm_id: str) -> VMResponse | None:
        vm = VM_STORE.get(vm_id)
        if not vm:
            return None

        updated_vm = vm.model_copy(update={"status": VMStatus.active})
        VM_STORE[vm_id] = updated_vm
        return updated_vm

    def stop_vm(self, vm_id: str) -> VMResponse | None:
        vm = VM_STORE.get(vm_id)
        if not vm:
            return None

        updated_vm = vm.model_copy(update={"status": VMStatus.shutoff})
        VM_STORE[vm_id] = updated_vm
        return updated_vm

    def reboot_vm(self, vm_id: str) -> VMResponse | None:
        vm = VM_STORE.get(vm_id)
        if not vm:
            return None

        updated_vm = vm.model_copy(update={"status": VMStatus.reboot})
        VM_STORE[vm_id] = updated_vm
        return updated_vm

    def reset(self) -> None:
        VM_STORE.clear()
