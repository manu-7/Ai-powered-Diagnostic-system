from sqlalchemy import Column, Integer, String, ForeignKey
from src.database import Base

class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, index=True)
    center_id = Column(Integer, ForeignKey("centers.id"))
    test_name = Column(String)
    price = Column(Integer)
    description = Column(String)
