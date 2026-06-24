from enum import StrEnum

from pydantic import BaseModel, Field


class CreateVMRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=128)
    image_id: str = Field(..., min_length=1)
    flavor_id: str = Field(..., min_length=1)
    network_id: str = Field(..., min_length=1)


class VMStatus(StrEnum):
    building = "BUILDING"
    active = "ACTIVE"
    shutoff = "SHUTOFF"
    reboot = "REBOOT"
    deleted = "DELETED"


class VMResponse(BaseModel):
    id: str
    name: str
    status: VMStatus
    image_id: str
    flavor_id: str
    network_id: str
