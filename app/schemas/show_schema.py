from pydantic import BaseModel

class ShowCreate(BaseModel):
    showId: str
    movieId: str
    theatreId: str
    show_date: str
    show_time: str
    price: int