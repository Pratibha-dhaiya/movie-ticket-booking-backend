from fastapi import APIRouter
from app.schemas.movie_schema import MovieCreate
from app.database.database import SessionLocal
from app.models.movie import Movie

router = APIRouter()


# Create Movie
@router.post("/movies")
def create_movie(movie: MovieCreate):

    db = SessionLocal()

    new_movie = Movie(
        movieId=movie.movieId,
        title=movie.title,
        genre=movie.genre,
        director=movie.director,
        cast=movie.cast,
        language=movie.language,
        duration=movie.duration,
        release_date=movie.release_date,
        rating=movie.rating
    )

    db.add(new_movie)
    db.commit()
    db.close()

    return {"message": "Movie created successfully"}


# Get All Movies
@router.get("/movies")
def get_movies():

    db = SessionLocal()

    movies = db.query(Movie).all()

    db.close()

    return movies