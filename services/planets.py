import swisseph as swe

def calculate_planets(jd):
    return {
        "sun": swe.calc_ut(jd, swe.SUN)[0][0],
        "moon": swe.calc_ut(jd, swe.MOON)[0][0],
        "mercury": swe.calc_ut(jd, swe.MERCURY)[0][0],
        "venus": swe.calc_ut(jd, swe.VENUS)[0][0],
        "mars": swe.calc_ut(jd, swe.MARS)[0][0],
        "jupiter": swe.calc_ut(jd, swe.JUPITER)[0][0],
        "saturn": swe.calc_ut(jd, swe.SATURN)[0][0],
    }