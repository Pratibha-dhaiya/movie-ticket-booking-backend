from pydantic import BaseModel

class SeatCreate(BaseModel):
    seatId: str
    showId: str
    seat_number: str
    status: str