import csv
import numpy as np
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "auteur_movies.csv"
RESULTS_DIR = ROOT / "results"
OUTPUT_PATH = RESULTS_DIR / "answers.txt"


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
    RESULTS_DIR.mkdir(exist_ok=True)

    lines = []

    def report(text=""):
        lines.append(str(text))

    # Общая статистика
    ratings = [
        to_number(movie["avg_vote"])
        for movie in movies
    ]
    ratings = [x for x in ratings if x is not None]

    durations = [
        to_number(movie["duration"])
        for movie in movies
    ]
    durations = [x for x in durations if x is not None]

    report("=== ОБЩАЯ СТАТИСТИКА ===")
    report(f"Количество фильмов: {len(movies)}")
    report(f"Сумма оценок: {sum(ratings):.2f}")
    report(f"Средняя оценка: {np.mean(ratings):.2f}")
    report(f"Средняя продолжительность: {np.mean(durations):.2f} мин.")
    report()

    # Распределение по десятилетиям
    decades = Counter(
        (int(movie["year"]) // 10) * 10
        for movie in movies
        if movie["year"].strip()
    )

    report("=== ФИЛЬМЫ ПО ДЕСЯТИЛЕТИЯМ ===")
    for decade, count in sorted(decades.items()):
        report(f"{decade}-е: {count}")
    report()

    # Распределение по странам
    countries = Counter(
        movie["country"].strip()
        for movie in movies
        if movie["country"].strip()
    )

    report("=== ТОП-10 СТРАН ===")
    for country, count in countries.most_common(10):
        report(f"{country}: {count}")

    most_common_country, most_common_count = countries.most_common(1)[0]
    report(
        f"Наиболее представленная категория: "
        f"{most_common_country} ({most_common_count})"
    )
    report()

    # Сравнение Франции и Швеции
    report("=== СРАВНЕНИЕ ФРАНЦИИ И ШВЕЦИИ ===")

    for country in ["France", "Sweden"]:
        group = [
            movie for movie in movies
            if movie["country"].strip() == country
        ]

        group_ratings = [
            to_number(movie["avg_vote"])
            for movie in group
        ]
        group_ratings = [x for x in group_ratings if x is not None]

        if group_ratings:
            report(f"{country}:")
            report(f"  Количество фильмов: {len(group)}")
            report(
                f"  Средняя оценка: "
                f"{np.mean(group_ratings):.2f}"
            )

    report()

    # Разница оценок критиков и зрителей
    differences = [
        to_number(movie["critics_vote"])
        - to_number(movie["public_vote"])
        for movie in movies
        if to_number(movie["critics_vote"]) is not None
        and to_number(movie["public_vote"]) is not None
    ]

    report("=== РАЗНИЦА ОЦЕНОК ===")
    report(
        "Средняя разница (критики - зрители): "
        f"{np.mean(differences):.2f}"
    )
    report()

    # NumPy
    valid_movies = [
        movie for movie in movies
        if to_number(movie["avg_vote"]) is not None
        and to_number(movie["duration"]) is not None
    ]

    numpy_ratings = np.array([
        float(movie["avg_vote"])
        for movie in valid_movies
    ])

    numpy_durations = np.array([
        float(movie["duration"])
        for movie in valid_movies
    ])

    matrix = np.column_stack((
        numpy_durations,
        numpy_ratings
    ))

    above_average = numpy_ratings[
        numpy_ratings > np.mean(numpy_ratings)
    ]

    report("=== NUMPY ===")
    report(f"Размер массива оценок: {numpy_ratings.shape}")
    report(f"Количество элементов: {numpy_ratings.size}")
    report(f"Средняя оценка: {np.mean(numpy_ratings):.2f}")
    report(f"Максимальная оценка: {np.max(numpy_ratings)}")
    report(f"Минимальная оценка: {np.min(numpy_ratings)}")
    report(
        f"Количество оценок выше среднего: "
        f"{above_average.size}"
    )
    report(f"Размер двумерного массива: {matrix.shape}")
    report("Первые пять строк двумерного массива:")
    report(matrix[:5])
    report(f"Средняя продолжительность: {np.mean(numpy_durations):.2f}")
    report(f"Максимальная продолжительность: {np.max(numpy_durations)}")

    # Сохранение и вывод
    result_text = "\n".join(lines)

    OUTPUT_PATH.write_text(result_text, encoding="utf-8")

    print(result_text)
    print(f"\nРезультаты сохранены: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
