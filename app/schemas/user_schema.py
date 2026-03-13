from pydantic import BaseModel

class UserCreate(BaseModel):
    userId: str
    username: str
    email: str
    password: str
    phone: str
    role: str
    address: str