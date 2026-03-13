from fastapi import APIRouter
from app.schemas.booking_schema import BookingCreate
from app.database.database import SessionLocal
from app.models.booking import Booking
from app.models.seat import Seat

router = APIRouter()

@router.post("/bookings")
def create_booking(booking: BookingCreate):

    db = SessionLocal()

    seat = db.query(Seat).filter(Seat.seatId == booking.seatId).first()

    if seat is None:
        db.close()
        return {"error": "Seat not found"}

    if seat.status == "BOOKED":
        db.close()
        return {"error": "Seat already booked"}

    new_booking = Booking(
        bookingId=booking.bookingId,
        userId=booking.userId,
        showId=booking.showId,
        seatId=booking.seatId,
        booking_status=booking.booking_status
    )

    seat.status = "BOOKED"

    db.add(new_booking)
    db.commit()

    db.close()

    return {"message": "Booking successful"}