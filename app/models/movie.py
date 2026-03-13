from sqlalchemy import Column, String, Integer
from app.database.database import Base

class Movie(Base):
    __tablename__ = "movies"

    movieId = Column(String(50), primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    genre = Column(String(100))
    director = Column(String(100))
    cast = Column(String(255))
    language = Column(String(50))
    duration = Column(Integer)
    release_date = Column(String(20))
    rating = Column(String(10))