from fastapi import FastAPI
from app.database.database import engine, Base
from app.models import user, movie, theatre, show, seat, booking
from app.routes import user_routes, movie_routes, theatre_routes, show_routes, seat_routes, booking_routes

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(user_routes.router)
app.include_router(movie_routes.router)
app.include_router(theatre_routes.router)
app.include_router(show_routes.router)
app.include_router(seat_routes.router)
app.include_router(booking_routes.router)
@app.get("/")
def test_connection():
    return {"message": "API running"}