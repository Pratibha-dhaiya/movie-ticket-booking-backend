from pydantic import BaseModel

class TheatreCreate(BaseModel):
    theatreId: str
    name: str
    location: str
    owner: str
    total_screens: int