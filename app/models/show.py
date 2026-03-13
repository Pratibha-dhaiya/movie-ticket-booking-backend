from sqlalchemy import Column, String, Integer, ForeignKey
from app.database.database import Base

class Show(Base):
    __tablename__ = "shows"

    showId = Column(String(50), primary_key=True, index=True)

    movieId = Column(String(50), ForeignKey("movies.movieId"))
    theatreId = Column(String(50), ForeignKey("theatres.theatreId"))

    show_date = Column(String(20))
    show_time = Column(String(20))
    price = Column(Integer)