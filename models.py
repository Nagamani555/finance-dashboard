from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class Record(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(String, index=True)
    category = Column(String, index=True)
    date = Column(Date, index=True)
    notes = Column(String)