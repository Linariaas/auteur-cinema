import csv
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "auteur_movies.csv"


def load_data():
    """Загружает данные о фильмах из CSV."""
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def to_number(value):
    """Преобразует значение в число."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def analyze():
    movies = load_data()

    ratings = [
        to_number(movie["avg_vote"])
        for movie in movies
    ]
    durations = [
        to_number(movie["duration"])
        for movie in movies
    ]

    ratings = [x for x in ratings if x is not None]
    durations = [x for x in durations if x is not None]

    years = [
        int(movie["year"])
        for movie in movies
        if movie["year"].strip()
    ]

    decades = Counter((year // 10) * 10 for year in years)

    countries = Counter(
        movie["country"].strip()
        for movie in movies
        if movie["country"].strip()
    )

    differences = [
        critics - public
        for movie in movies
        if (critics := to_number(movie["critics_vote"])) is not None
        and (public := to_number(movie["public_vote"])) is not None
    ]

    print("ОБЩАЯ СТАТИСТИКА")
    print(f"Количество фильмов: {len(movies)}")
    print(f"Средняя оценка: {sum(ratings) / len(ratings):.2f}")
    print(
        f"Средняя продолжительность: "
        f"{sum(durations) / len(durations):.2f} мин."
    )

    print("\nФИЛЬМЫ ПО ДЕСЯТИЛЕТИЯМ")
    for decade, count in sorted(decades.items()):
        print(f"{decade}-е: {count}")

    print("\nТОП-10 СТРАН")
    for country, count in countries.most_common(10):
        print(f"{country}: {count}")

    print("\nРАСХОЖДЕНИЕ ОЦЕНОК")
    if differences:
        average_difference = sum(differences) / len(differences)
        print(
            "Средняя разница (критики - зрители): "
            f"{average_difference:.2f}"
        )


if __name__ == "__main__":
    analyze()