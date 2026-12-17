import json
from math import floor
def parse_line(line):
    parts = line.strip().split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    rider = parts[0].strip()
    km_str = parts[1].strip()
    if not km_str.isdigit():
        raise ValueError("km must be a whole number")
    km = int(km_str)
    if km < 1 or km > 150:
        raise ValueError("km must be from 1 to 150")
    return (rider, km)
def points_earned(km):
    return floor(km / 10)
def load_totals(filename):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv", "r") as f:
        f.readline()  # Skip header (line 1)
        lines = f.readlines()
except FileNotFoundError:
    print("File today.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_km = 0
    errors = []
    line_number = 2
    for line in lines:
        if line.strip() == "":
            line_number += 1
            continue
        try:
            rider, km = parse_line(line)
            totals[rider] = totals.get(rider, 0) + km
            today_km += km
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")
        line_number += 1
    with open("errors.txt", "w") as f:
        for err in errors:
            f.write(err + "\n")
    with open("totals.json", "w") as f:
        json.dump(totals, f, indent=2)
    with open("history.txt", "a") as f:
        f.write(f"{accepted} accepted, {rejected} rejected, {today_km} km\n")
    print(f"Accepted rides: {accepted}")
    print(f"Rejected rides: {rejected}")
    print(f"Kilometres today: {today_km}")
    print(f"Points earned: {points_earned(today_km)}")
    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        top_rider = None
        top_km = -1
        for name, km in totals.items():
            print(f"  {name}: {km}")
            if km > top_km:
                top_km = km
                top_rider = name
        print(f"Top rider: {top_rider} ({top_km} km)")