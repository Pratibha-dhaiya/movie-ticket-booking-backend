from sqlalchemy import Column, String, ForeignKey
from app.database.database import Base

class Booking(Base):
    __tablename__ = "bookings"

    bookingId = Column(String(50), primary_key=True, index=True)

    userId = Column(String(50), ForeignKey("users.userId"))
    showId = Column(String(50), ForeignKey("shows.showId"))
    seatId = Column(String(50), ForeignKey("seats.seatId"))

    booking_status = Column(String(20))