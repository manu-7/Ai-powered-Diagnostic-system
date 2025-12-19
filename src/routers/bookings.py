from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from src.database import SessionLocal
from src.models.booking import Booking
from src.auth import get_current_user
from src.models.user import User

router = APIRouter(prefix="/api/bookings", tags=["Bookings"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class BookingCreate(BaseModel):
    center_id: int
    package_id: int
    status: str = "pending"


@router.post("/")
def create_booking(
    data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    booking = Booking(
        user_id=current_user.id,
        center_id=data.center_id,
        package_id=data.package_id,
        status=data.status
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return {"id": booking.id, "status": booking.status}


@router.get("/my")
def my_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return db.query(Booking).filter(Booking.user_id == current_user.id).all()
