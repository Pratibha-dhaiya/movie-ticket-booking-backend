from fastapi import APIRouter
from app.schemas.user_schema import UserCreate
from app.database.database import SessionLocal
from app.models.user import User

router = APIRouter()

@router.post("/users")
def create_user(user: UserCreate):

    db = SessionLocal()

    new_user = User(
        userId=user.userId,
        username=user.username,
        email=user.email,
        password=user.password,
        phone=user.phone,
        role=user.role,
        address=user.address
    )

    db.add(new_user)
    db.commit()
    db.close()

    return {"message": "User created successfully"}