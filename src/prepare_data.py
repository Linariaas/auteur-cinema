import csv
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "filmtv_movies.csv"
OUTPUT_PATH = ROOT / "data" / "auteur_movies.csv"

DIRECTORS = [
    "Andrei Tarkovsky",
    "Aleksandr Sokurov",
    "Jean-Luc Godard",
    "Robert Bresson",
    "Federico Fellini",
    "Michelangelo Antonioni",
    "Akira Kurosawa",
    "Yasujiro Ozu",
    "Ingmar Bergman",
    "Abbas Kiarostami",
    "David Lynch",
    "Wim Wenders",
    "Agnes Varda",
]


def normalize(text):
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        char for char in text
        if not unicodedata.combining(char)
    )
    return text.lower().replace("-", " ").strip()


def prepare_data():
    selected = []

    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)

        for row in rows:
            try:
                year = int(row["year"])
            except (ValueError, TypeError):
                continue

            if not 1950 <= year <= 2020:
                continue

            directors = normalize(row["directors"])

            if any(
                normalize(name) in directors
                for name in DIRECTORS
            ):
                selected.append(row)

    with open(
        OUTPUT_PATH,
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=selected[0].keys()
        )
        writer.writeheader()
        writer.writerows(selected)

    print("ИТОГОВАЯ ВЫБОРКА")
    print(f"Количество фильмов: {len(selected)}")
    print(
        f"Период: {min(int(row['year']) for row in selected)}–"
        f"{max(int(row['year']) for row in selected)}"
    )

    countries = {
        row["country"]
        for row in selected
        if row["country"].strip()
    }

    print(f"Уникальных значений страны: {len(countries)}")
    print(f"Файл сохранён: {OUTPUT_PATH}")


if __name__ == "__main__":
    prepare_data()