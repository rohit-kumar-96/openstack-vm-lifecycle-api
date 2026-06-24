import openstack

from app.providers.vm_provider import VMProvider
from app.schemas.vm import CreateVMRequest, VMResponse


class OpenStackProvider(VMProvider):

    def __init__(self):

        self.conn = openstack.connect()

    def create_vm(self, request: CreateVMRequest) -> VMResponse:

        server = self.conn.compute.create_server(
            name=request.name,
            image_id=request.image_id,
            flavor_id=request.flavor_id,
            networks=[{"uuid": request.network_id}],
        )

        return self._to_response(server, request)

    def get_vm(self, vm_id: str) -> VMResponse | None:
        server = self.conn.compute.find_server(vm_id)
        if not server:
            return None

        return self._to_response(server)

    def list_vms(self) -> list[VMResponse]:
        return [self._to_response(server) for server in self.conn.compute.servers()]

    def delete_vm(self, vm_id: str) -> VMResponse | None:
        server = self.conn.compute.find_server(vm_id)
        if not server:
            return None

        vm = self._to_response(server)
        self.conn.compute.delete_server(server)
        return vm

    def start_vm(self, vm_id: str) -> VMResponse | None:
        server = self.conn.compute.find_server(vm_id)
        if not server:
            return None

        self.conn.compute.start_server(server)
        return self._to_response(server)

    def stop_vm(self, vm_id: str) -> VMResponse | None:
        server = self.conn.compute.find_server(vm_id)
        if not server:
            return None

        self.conn.compute.stop_server(server)
        return self._to_response(server)

    def reboot_vm(self, vm_id: str) -> VMResponse | None:
        server = self.conn.compute.find_server(vm_id)
        if not server:
            return None

        self.conn.compute.reboot_server(server, reboot_type="SOFT")
        return self._to_response(server)

    def _to_response(
        self,
        server,
        request: CreateVMRequest | None = None,
    ) -> VMResponse:
        image_id = getattr(server, "image_id", None) or getattr(server, "image", {}).get("id", "")
        flavor_id = getattr(server, "flavor_id", None) or getattr(server, "flavor", {}).get("id", "")
        network_id = ""

        if request:
            image_id = request.image_id
            flavor_id = request.flavor_id
            network_id = request.network_id

        return VMResponse(
            id=server.id,
            name=server.name,
            status=server.status,
            image_id=image_id,
            flavor_id=flavor_id,
            network_id=network_id,
        )
