from app.config import PROVIDER, logger
from app.providers.mock_provider import MockProvider
from app.providers.openstack_provider import OpenStackProvider
from app.providers.vm_provider import VMProvider
from app.schemas.vm import CreateVMRequest, VMResponse


class OpenStackService:
    def __init__(self, provider: VMProvider | None = None):
        self.provider = provider or self._build_provider()

    def create_vm(self, request: CreateVMRequest) -> VMResponse:
        logger.info(
            "Creating VM name=%s image=%s flavor=%s network=%s",
            request.name,
            request.image_id,
            request.flavor_id,
            request.network_id,
        )
        return self.provider.create_vm(request)

    def get_vm(self, vm_id: str) -> VMResponse | None:
        logger.info("Fetching VM id=%s", vm_id)
        return self.provider.get_vm(vm_id)

    def list_vms(self) -> list[VMResponse]:
        logger.info("Listing all VMs")
        return self.provider.list_vms()

    def delete_vm(self, vm_id: str) -> VMResponse | None:
        logger.info("Deleting VM id=%s", vm_id)
        return self.provider.delete_vm(vm_id)

    def start_vm(self, vm_id: str) -> VMResponse | None:
        logger.info("Starting VM id=%s", vm_id)
        return self.provider.start_vm(vm_id)

    def stop_vm(self, vm_id: str) -> VMResponse | None:
        logger.info("Stopping VM id=%s", vm_id)
        return self.provider.stop_vm(vm_id)

    def reboot_vm(self, vm_id: str) -> VMResponse | None:
        logger.info("Rebooting VM id=%s", vm_id)
        return self.provider.reboot_vm(vm_id)

    def _build_provider(self) -> VMProvider:
        if PROVIDER == "openstack":
            return OpenStackProvider()

        return MockProvider()
