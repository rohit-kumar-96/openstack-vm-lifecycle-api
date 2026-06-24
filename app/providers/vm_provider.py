from abc import ABC, abstractmethod

from app.schemas.vm import CreateVMRequest, VMResponse


class VMProvider(ABC):

    @abstractmethod
    def create_vm(self, request: CreateVMRequest) -> VMResponse:
        pass

    @abstractmethod
    def get_vm(self, vm_id: str) -> VMResponse | None:
        pass

    @abstractmethod
    def list_vms(self) -> list[VMResponse]:
        pass

    @abstractmethod
    def delete_vm(self, vm_id: str) -> VMResponse | None:
        pass

    @abstractmethod
    def start_vm(self, vm_id: str) -> VMResponse | None:
        pass

    @abstractmethod
    def stop_vm(self, vm_id: str) -> VMResponse | None:
        pass

    @abstractmethod
    def reboot_vm(self, vm_id: str) -> VMResponse | None:
        pass
