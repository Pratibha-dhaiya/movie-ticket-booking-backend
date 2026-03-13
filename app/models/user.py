from sqlalchemy import Column, String
from app.database.database import Base

class User(Base):
    __tablename__ = "users"

    userId = Column(String(50), primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    phone = Column(String(20))
    role = Column(String(20))
    address = Column(String(255))