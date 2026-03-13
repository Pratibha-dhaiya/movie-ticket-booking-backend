from sqlalchemy import Column, String, ForeignKey
from app.database.database import Base

class Seat(Base):
    __tablename__ = "seats"

    seatId = Column(String(50), primary_key=True, index=True)

    showId = Column(String(50), ForeignKey("shows.showId"))

    seat_number = Column(String(10))
    status = Column(String(20))