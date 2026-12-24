import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "auteur_movies.csv"


def load_data():
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def check_missing_values(movies):
    """Подсчитывает пропущенные значения в важных столбцах."""
    columns = ["title", "year", "country", "directors",
               "avg_vote", "duration"]

    print("ПРОПУЩЕННЫЕ ЗНАЧЕНИЯ")

    for column in columns:
        missing = sum(
            1 for movie in movies
            if not movie[column].strip()
        )
        print(f"{column}: {missing}")


def check_duplicates(movies):
    """Проверяет повторяющиеся идентификаторы фильмов."""
    ids = [movie["filmtv_id"] for movie in movies]
    duplicates = len(ids) - len(set(ids))

    print("\nПОВТОРЯЮЩИЕСЯ ЗАПИСИ")
    print(f"Количество повторяющихся ID: {duplicates}")


def check_ranges(movies):
    """Проверяет допустимые диапазоны оценок и продолжительности."""
    ratings = []
    durations = []

    for movie in movies:
        try:
            ratings.append(float(movie["avg_vote"]))
        except (ValueError, TypeError):
            pass

        try:
            durations.append(float(movie["duration"]))
        except (ValueError, TypeError):
            pass

    invalid_ratings = sum(
        1 for rating in ratings
        if not 0 <= rating <= 10
    )

    invalid_durations = sum(
        1 for duration in durations
        if duration <= 0
    )

    print("\nПРОВЕРКА ДИАПАЗОНОВ")
    print(f"Оценок вне диапазона 0–10: {invalid_ratings}")
    print(f"Неположительных значений продолжительности: {invalid_durations}")


def main():
    movies = load_data()

    print(f"Всего проверено фильмов: {len(movies)}\n")

    check_missing_values(movies)
    check_duplicates(movies)
    check_ranges(movies)


if __name__ == "__main__":
    main()