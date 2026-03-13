from pydantic import BaseModel

class MovieCreate(BaseModel):
    movieId: str
    title: str
    genre: str
    director: str
    cast: str
    language: str
    duration: int
    release_date: str
    rating: str