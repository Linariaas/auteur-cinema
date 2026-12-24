import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "filmtv_movies.csv"

directors_to_find = [
    "Parajanov",
    "Tarkovsky",
    "Sokurov",
    "Godard",
    "Bresson",
    "Fellini",
    "Antonioni",
    "Kurosawa",
    "Ozu",
    "Bergman",
    "Wong Kar Wai",
    "Kiarostami",
    "Lynch",
    "Wenders",
    "Bunuel",
    "Varda"
]

with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print("ПОИСК РЕЖИССЁРОВ\n")

for director in directors_to_find:
    matches = [
        row for row in rows
        if director.lower() in row["directors"].lower()
    ]

    print(f"{director}: {len(matches)} фильмов")

    for movie in matches[:3]:
        print(
            f"  {movie['year']} — "
            f"{movie['title']} ({movie['directors']})"
        )