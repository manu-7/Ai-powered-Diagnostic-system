from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from src.database import SessionLocal
from src.models.center import Center

router = APIRouter(prefix="/api/centers", tags=["Centers"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class CenterCreate(BaseModel):
    name: str
    address: str
    city: str
    rating: int | None = None


@router.post("/", response_model=dict)
def create_center(data: CenterCreate, db: Session = Depends(get_db)):
    center = Center(**data.dict())
    db.add(center)
    db.commit()
    db.refresh(center)
    return {"id": center.id, "name": center.name, "city": center.city}


@router.get("/")
def get_centers(db: Session = Depends(get_db)):
    return db.query(Center).all()


@router.get("/{center_id}")
def get_center(center_id: int, db: Session = Depends(get_db)):
    center = db.query(Center).filter(Center.id == center_id).first()
    if not center:
        raise HTTPException(status_code=404, detail="Center not found")
    return center
