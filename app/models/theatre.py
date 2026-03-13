from sqlalchemy import Column, String, Integer
from app.database.database import Base

class Theatre(Base):
    __tablename__ = "theatres"

    theatreId = Column(String(50), primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    location = Column(String(255))
    owner = Column(String(150))
    total_screens = Column(Integer)