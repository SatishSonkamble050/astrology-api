import swisseph as swe

def to_julian(date_str, time_str):
    year, month, day = map(int, date_str.split("-"))
    hour, minute = map(int, time_str.split(":"))
    hour_decimal = hour + minute / 60.0
    return swe.julday(year, month, day, hour_decimal)