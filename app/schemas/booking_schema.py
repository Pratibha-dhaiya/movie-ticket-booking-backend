from pydantic import BaseModel

class BookingCreate(BaseModel):
    bookingId: str
    userId: str
    showId: str
    seatId: str
    booking_status: str