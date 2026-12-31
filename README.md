# Planets

A short Python script that finds the biggest planet in the solar system and compares its width
with Earth's.

This project is part of my [Data Science Projects](https://github.com/yohannzapata/data-sci)
collection.

## Dataset

`planets.csv` has one row for each of the eight planets. The values come from the
[NASA Planetary Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/), read on
31 December 2026.

NASA content is [generally not subject to copyright](https://www.nasa.gov/nasa-brand-center/images-and-media/)
in the United States. NASA asks to be acknowledged as the source.

| Column | Description |
|--------|-------------|
| `planet` | Name of the planet |
| `diameter_km` | Diameter in kilometres |

## Getting Started

You need [Python 3.12](https://www.python.org/downloads/) or later. No extra packages are needed.

```bash
git clone https://github.com/yohannzapata/ds-planets.git
cd ds-planets
python main.py
```

## Results

```
Biggest planet: Jupiter
Diameter: 142984 km
That is 11.2 Earths wide
```

Jupiter is the biggest planet. It is about 11 times as wide as Earth.

## Project Structure

```
ds-planets/
├── main.py        Script that finds the biggest planet
├── planets.csv    Planet diameters
└── README.md
```

## License

This project is licensed under the [MIT License](LICENSE).
