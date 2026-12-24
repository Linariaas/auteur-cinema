import csv
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "auteur_movies.csv"
CHARTS_DIR = ROOT / "charts"

CHARTS_DIR.mkdir(exist_ok=True)


def load_data():
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def to_number(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def main():
    movies = load_data()

    # 1. Количество фильмов по десятилетиям
    decades = Counter(
        (int(movie["year"]) // 10) * 10
        for movie in movies
    )

    x = sorted(decades)
    y = [decades[decade] for decade in x]

    plt.figure(figsize=(9, 5))
    plt.plot(x, y, marker="o")
    plt.title("Количество фильмов по десятилетиям")
    plt.xlabel("Десятилетие")
    plt.ylabel("Количество фильмов")
    plt.xticks(x)
    plt.grid()
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "decades.png")
    plt.close()

    # 2. Топ-10 стран
    countries = Counter(
        movie["country"].strip()
        for movie in movies
        if movie["country"].strip()
    )

    top_countries = countries.most_common(10)

    names = [item[0] for item in top_countries]
    counts = [item[1] for item in top_countries]

    plt.figure(figsize=(10, 6))
    plt.bar(names, counts)
    plt.title("Топ-10 стран по количеству фильмов")
    plt.xlabel("Страна или комбинация стран")
    plt.ylabel("Количество фильмов")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "countries.png")
    plt.close()

    # 3. Распределение оценок
    ratings = [
        to_number(movie["avg_vote"])
        for movie in movies
    ]
    ratings = [value for value in ratings if value is not None]

    plt.figure(figsize=(9, 5))
    plt.hist(ratings, bins=10, edgecolor="black")
    plt.title("Распределение оценок фильмов")
    plt.xlabel("Средняя оценка")
    plt.ylabel("Количество фильмов")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "ratings.png")
    plt.close()

    # 4. Продолжительность и оценка
    pairs = [
        (to_number(movie["duration"]), to_number(movie["avg_vote"]))
        for movie in movies
    ]

    pairs = [
        pair for pair in pairs
        if pair[0] is not None and pair[1] is not None
    ]

    durations = [pair[0] for pair in pairs]
    ratings = [pair[1] for pair in pairs]

    plt.figure(figsize=(9, 5))
    plt.scatter(durations, ratings)
    plt.title("Зависимость оценки от продолжительности")
    plt.xlabel("Продолжительность (минуты)")
    plt.ylabel("Средняя оценка")
    plt.tight_layout()
    plt.savefig(CHARTS_DIR / "duration_rating.png")
    plt.close()

    print("Все четыре графика сохранены в папке charts.")


if __name__ == "__main__":
    main()