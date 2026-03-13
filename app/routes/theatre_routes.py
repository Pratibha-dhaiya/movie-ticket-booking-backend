from fastapi import APIRouter
from app.schemas.theatre_schema import TheatreCreate
from app.database.database import SessionLocal
from app.models.theatre import Theatre

router = APIRouter()


# Create Theatre
@router.post("/theatres")
def create_theatre(theatre: TheatreCreate):

    db = SessionLocal()

    new_theatre = Theatre(
        theatreId=theatre.theatreId,
        name=theatre.name,
        location=theatre.location,
        owner=theatre.owner,
        total_screens=theatre.total_screens
    )

    db.add(new_theatre)
    db.commit()
    db.close()

    return {"message": "Theatre created successfully"}


# Get All Theatres
@router.get("/theatres")
def get_theatres():

    db = SessionLocal()

    theatres = db.query(Theatre).all()

    db.close()

    return theatres