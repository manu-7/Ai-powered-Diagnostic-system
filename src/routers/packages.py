from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from src.database import SessionLocal
from src.models.package import Package

router = APIRouter(prefix="/api/packages", tags=["Packages"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class PackageCreate(BaseModel):
    center_id: int
    test_name: str
    price: float
    description: str


@router.post("/", response_model=dict)
def create_package(data: PackageCreate, db: Session = Depends(get_db)):
    package = Package(**data.dict())
    db.add(package)
    db.commit()
    db.refresh(package)
    return {"id": package.id, "center_id": package.center_id, "test_name": package.test_name, "price": package.price}


@router.get("/")
def get_packages(db: Session = Depends(get_db)):
    return db.query(Package).all()


@router.get("/center/{center_id}")
def get_packages_by_center(center_id: int, db: Session = Depends(get_db)):
    return db.query(Package).filter(Package.center_id == center_id).all()
