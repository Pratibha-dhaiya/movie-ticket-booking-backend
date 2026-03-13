from fastapi import APIRouter
from app.schemas.seat_schema import SeatCreate
from app.database.database import SessionLocal
from app.models.seat import Seat

router = APIRouter()


# Create Seat
@router.post("/seats")
def create_seat(seat: SeatCreate):

    db = SessionLocal()

    new_seat = Seat(
        seatId=seat.seatId,
        showId=seat.showId,
        seat_number=seat.seat_number,
        status=seat.status
    )

    db.add(new_seat)
    db.commit()
    db.close()

    return {"message": "Seat created successfully"}


# Get Seats of a Show
@router.get("/seats/{show_id}")
def get_seats(show_id: str):

    db = SessionLocal()

    seats = db.query(Seat).filter(Seat.showId == show_id).all()

    db.close()

    return seats