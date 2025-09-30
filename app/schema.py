from pydantic import BaseModel, Field
from enum import Enum

class shipment_Status(str,Enum):
    placed = "placed"
    delevered = "delevered"
    in_transit = "in_transit"
    returned = "returned"
    shipped= "shipped"
    processing= "processing"

class Base_Shipment(BaseModel):
        content: str 
        weight: float = Field(le=25)

# get 
class ShipmentRead(Base_Shipment):
    status: shipment_Status
# post
class ShipmentCreate(Base_Shipment):
    status: shipment_Status

class ShipmentUpdate(BaseModel):
    content: str | None = Field(default=None)
    weight: float | None = Field(default=None, le=25)
    status: shipment_Status