"""Чтение CSV-файла с объявлениями о продаже подержанных автомобилей (США)."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "source.csv"


def read_rows(path=DATA_PATH):
    """Читает CSV и возвращает список словарей (все значения - строки)."""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def convert_row(raw):
    """Превращает строку CSV в словарь с числами там, где они нужны."""
    return {
        "price": float(raw["price"]),
        "brand": raw["brand"].strip(),
        "model": raw["model"].strip(),
        "year": int(raw["year"]),
        "mileage": float(raw["mileage"]),
        "title_status": raw["title_status"].strip(),
        "state": raw["state"].strip(),
    }


def load_cars(path=DATA_PATH):
    """Возвращает (список автомобилей, число строк, которые не удалось разобрать)."""
    cars = []
    broken = 0
    for raw in read_rows(path):
        try:
            cars.append(convert_row(raw))
        except (ValueError, KeyError):
            broken += 1
    return cars, broken


def only_priced(cars):
    """Оставляет объявления с ценой больше 0 (цена 0 - значит, цена не указана)."""
    return [car for car in cars if car["price"] > 0]


if __name__ == "__main__":
    all_cars, bad = load_cars()
    print("Прочитано строк:", len(all_cars), "| не разобрано:", bad)
    print("Первая запись:", all_cars[0])
