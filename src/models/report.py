from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.database import Base

class Report(Base):
    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)
    booking_id = Column(Integer, ForeignKey("bookings.id"), nullable=False)
    report_url = Column(String, nullable=False)

    # Back-populates the Booking.reports relationship
    booking = relationship("Booking", back_populates="reports")
