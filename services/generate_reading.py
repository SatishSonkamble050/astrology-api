import json
import os

BASE_DIR = os.path.dirname(__file__)
RULES_PATH = os.path.join(BASE_DIR, "rules.json")

with open(RULES_PATH, "r") as f:
    rules = json.load(f)

def generate_reading(planets):
    result = []

    for planet, data in planets.items():
        sign = data["sign"]

        if planet in rules and sign in rules[planet]:
            result.append(rules[planet][sign])

    return " ".join(result)