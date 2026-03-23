ZODIAC_SIGNS = [
    "Aries","Taurus","Gemini","Cancer",
    "Leo","Virgo","Libra","Scorpio",
    "Sagittarius","Capricorn","Aquarius","Pisces"
]

def get_sign(degree):
    return ZODIAC_SIGNS[int(degree // 30)]