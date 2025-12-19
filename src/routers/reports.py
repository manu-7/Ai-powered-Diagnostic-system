from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from src.database import SessionLocal
from src.models.report import Report
from src.auth import get_current_user
from src.models.user import User

router = APIRouter(prefix="/api/reports", tags=["Reports"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class ReportCreate(BaseModel):
    booking_id: int
    report_url: str


@router.post("/")
def upload_report(
    data: ReportCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role not in ["center", "admin"]:
        raise HTTPException(status_code=403, detail="Access denied")

    report = Report(**data.dict())
    db.add(report)
    db.commit()
    db.refresh(report)

    return {"message": "Report uploaded successfully"}


@router.get("/booking/{booking_id}")
def get_report(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Report).filter(Report.booking_id == booking_id).all()
