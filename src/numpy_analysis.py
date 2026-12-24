import csv
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "auteur_movies.csv"


def load_data():
    with open(DATA_PATH, encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def main():
    movies = load_data()

    # Отбираем строки, в которых заполнены оба числовых поля
    valid_movies = [
        movie for movie in movies
        if movie["avg_vote"].strip()
        and movie["duration"].strip()
    ]

    # Создаём одномерные массивы NumPy
    ratings = np.array(
        [float(movie["avg_vote"]) for movie in valid_movies]
    )

    durations = np.array(
        [float(movie["duration"]) for movie in valid_movies]
    )

    years = np.array(
        [int(movie["year"]) for movie in valid_movies]
    )

    print("=== АНАЛИЗ NUMPY ===")

    # 1. Характеристики массива оценок
    print("\nМАССИВ ОЦЕНОК")
    print("Размер массива:", ratings.shape)
    print("Количество элементов:", ratings.size)
    print("Средняя оценка:", round(np.mean(ratings), 2))
    print("Максимальная оценка:", np.max(ratings))
    print("Минимальная оценка:", np.min(ratings))

    # 2. Фильтрация оценок выше среднего
    average_rating = np.mean(ratings)
    above_average = ratings[ratings > average_rating]

    print("\nОЦЕНКИ ВЫШЕ СРЕДНЕГО")
    print("Количество:", above_average.size)
    print("Значения:", above_average)

    # 3. Двумерный массив:
    # продолжительность, оценка
    matrix = np.column_stack((durations, ratings))

    print("\nДВУМЕРНЫЙ МАССИВ")
    print("Размерность:", matrix.shape)
    print("Первые пять строк:")
    print(matrix[:5])

    # 4. Срез двумерного массива
    print("\nСРЕЗ: ПЕРВЫЕ ПЯТЬ ФИЛЬМОВ")
    print("Продолжительность:", matrix[:5, 0])
    print("Оценки:", matrix[:5, 1])

    # 5. Дополнительная статистика
    print("\nПРОДОЛЖИТЕЛЬНОСТЬ")
    print("Средняя:", round(np.mean(durations), 2))
    print("Максимальная:", np.max(durations))

    print("\nГОДЫ ВЫПУСКА")
    print("Минимальный год:", np.min(years))
    print("Максимальный год:", np.max(years))


if __name__ == "__main__":
    main()
