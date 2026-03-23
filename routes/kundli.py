from fastapi import APIRouter
import swisseph as swe

from models.birth import BirthData
from services.julian import to_julian
from services.planets import calculate_planets
from services.houses import calculate_houses
from services.zodiac import get_sign
from services.generate_reading import generate_reading
from services.ai_reading import generate_ai_reading

router = APIRouter()

# config
swe.set_ephe_path('.')


def map_planets_to_signs(planets):
    result = {}
    for planet, degree in planets.items():
        result[planet] = {
            "degree": round(degree, 2),
            "sign": get_sign(degree)
        }
    return result


@router.post("/calculate")
def calculate_kundli(data: BirthData):
    # Step 1: Julian Date
    jd = to_julian(data.date, data.time)
    print("JD SINGS :", jd)

    # Step 2: Planet Positions
    planets_raw = calculate_planets(jd)

    # Step 3: Houses + Ascendant
    houses = calculate_houses(jd, data.lat, data.lon)
    asc_degree = houses[0]

    # Step 4: Mapping
    planets = map_planets_to_signs(planets_raw)

    ascendant = {
        "degree": round(asc_degree, 2),
        "sign": get_sign(asc_degree)
    }

    reading = generate_reading(planets)

    ai_reading = generate_ai_reading({
        "planets": planets,
        "ascendant": ascendant
    })



    house_signs = [
        {
            "degree": round(h, 2),
            "sign": get_sign(h)
        }
        for h in houses
    ]

    return {
        "ascendant": ascendant,
        "planets": planets,
        "houses": house_signs,
        "reading" : reading,
        "ai_ready" : ai_reading
    }