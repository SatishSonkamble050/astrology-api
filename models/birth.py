from pydantic import BaseModel

class BirthData(BaseModel):
    date: str   # YYYY-MM-DD
    time: str   # HH:MM
    lat: float
    lon: float