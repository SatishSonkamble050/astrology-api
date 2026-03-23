import swisseph as swe

def calculate_houses(jd, lat, lon):
    houses = swe.houses(jd, lat, lon)[0]
    return list(houses)