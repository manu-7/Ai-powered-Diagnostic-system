from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    center_id = Column(Integer, ForeignKey("centers.id"))
    package_id = Column(Integer, ForeignKey("packages.id"))
    status = Column(String, default="pending")

    
    reports = relationship("Report", back_populates="booking", cascade="all, delete-orphan")
