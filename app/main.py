from fastapi import FastAPI, HTTPException, status
from database import Database
from schema import ShipmentCreate, ShipmentRead, ShipmentUpdate
from typing import Any


app = FastAPI()
db = Database()
# @app.get("/shipment/latest")
# def latest_shipment():
#     id = max(shipments.keys())
#     return shipments[id]

@app.get("/shipment", response_model=ShipmentRead)
def shipment(id : int ) -> ShipmentRead:
    shipment = db.get(id)
    if shipment is None:
        # return {"msg":"Shipment is not available"}
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail="Shipment is not available"
        )
    return shipment

@app.post("/shipment")
# def submit_status(content : str, weight : float):
def submit_status(req_body: ShipmentCreate):
    new_id = db.create(req_body)
    return {"id" : new_id}

@app.patch("/shipment")
def patch_shipment(id: int, req_body: ShipmentUpdate) -> dict[str, Any]:
    shipment = db.update(id, req_body)
    return shipment

@app.delete("/shipment")
def remove_shipment(id : int)-> dict[str, str]:
    # shipments.pop(id)
    shipment = db.remove(id)
    return shipment

# @app.put("/shipment")
# def update_shipment(id: int, content: str, weight: float):
#     shipments[id] = {
#         "content": content,
#         "weight": weight 
#     }
#     return shipments[id]