from fastapi import APIRouter, Depends, Form, File, UploadFile
from sqlalchemy.orm import Session
from database import SessionLocal
from models.issue import Issue

router = APIRouter(prefix="/complaints", tags=["complaints"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_complaint(
    title: str = Form(...),
    description: str = Form(...),
    latitude: float = Form(...),
    longitude: float = Form(...),
    image: UploadFile = File(None),
    db: Session = Depends(get_db),
):
    issue = Issue(
        title=title,
        description=description,
        latitude=latitude,
        longitude=longitude,
    )
    db.add(issue)
    db.commit()
    db.refresh(issue)

    # (Optional) Save uploaded image to disk
    if image:
        with open(f"uploads/{issue.id}_{image.filename}", "wb") as buffer:
            buffer.write(image.file.read())

    return {"message": "Complaint created successfully", "issue": issue.id}
