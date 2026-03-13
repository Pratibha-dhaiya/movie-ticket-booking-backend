from fastapi import APIRouter
from app.schemas.show_schema import ShowCreate
from app.database.database import SessionLocal
from app.models.show import Show

router = APIRouter()


# Create Show
@router.post("/shows")
def create_show(show: ShowCreate):

    db = SessionLocal()

    new_show = Show(
        showId=show.showId,
        movieId=show.movieId,
        theatreId=show.theatreId,
        show_date=show.show_date,
        show_time=show.show_time,
        price=show.price
    )

    db.add(new_show)
    db.commit()
    db.close()

    return {"message": "Show created successfully"}


# Get All Shows
@router.get("/shows")
def get_shows():

    db = SessionLocal()

    shows = db.query(Show).all()

    db.close()

    return shows