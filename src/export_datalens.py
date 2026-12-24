import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SOURCE = ROOT / "data" / "auteur_movies.csv"
TARGET = ROOT / "data" / "datalens_movies.csv"

FIELDS = [
    "filmtv_id",
    "title",
    "year",
    "genre",
    "duration",
    "country",
    "directors",
    "avg_vote",
    "critics_vote",
    "public_vote",
    "total_votes",
]

with open(SOURCE, "r", encoding="utf-8-sig", newline="") as source:
    reader = csv.DictReader(source)

    with open(TARGET, "w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(
            target,
            fieldnames=FIELDS,
            delimiter=",",
            quoting=csv.QUOTE_MINIMAL
        )

        writer.writeheader()

        for movie in reader:
            writer.writerow({
                field: movie[field]
                for field in FIELDS
            })

print(f"Файл создан: {TARGET}")