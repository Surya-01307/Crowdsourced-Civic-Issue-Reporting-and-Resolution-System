from fastapi import APIRouter, HTTPException
from models.complaint import Complaint
from database.mongo import complaints_collection

router = APIRouter()

@router.post("/complaints")
async def create_complaint(complaint: Complaint):
    complaint_dict = complaint.dict()
    result = await complaints_collection.insert_one(complaint_dict)
    if result.inserted_id:
        return {"success": True, "id": str(result.inserted_id)}
    raise HTTPException(status_code=500, detail="Failed to save complaint")

@router.get("/complaints")
async def get_complaints():
    complaints = []
    async for doc in complaints_collection.find():
        doc["_id"] = str(doc["_id"])
        complaints.append(doc)
    return complaints
