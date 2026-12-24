import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "filmtv_movies.csv"


def load_data():
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        print("СТОЛБЦЫ:")
        print(reader.fieldnames)

        rows = list(reader)

    print("\nКОЛИЧЕСТВО ЗАПИСЕЙ:", len(rows))

    print("\nПЕРВЫЕ 3 ЗАПИСИ:")
    for row in rows[:3]:
        print(row)

    return rows


if __name__ == "__main__":
    load_data()