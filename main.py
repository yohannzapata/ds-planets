import csv

# Read the table: one row per planet.
with open("planets.csv") as file:
    planets = list(csv.DictReader(file))

# Go through the planets one by one and remember the biggest so far.
biggest = "none"
biggest_diameter = 0

for planet in planets:
    diameter = int(planet["diameter_km"])
    if diameter > biggest_diameter:
        biggest = planet["planet"]
        biggest_diameter = diameter

print("Biggest planet:", biggest)
print("Diameter:", biggest_diameter, "km")

# Compare it with Earth.
for planet in planets:
    if planet["planet"] == "Earth":
        earth_diameter = int(planet["diameter_km"])

print("That is", round(biggest_diameter / earth_diameter, 1), "Earths wide")
