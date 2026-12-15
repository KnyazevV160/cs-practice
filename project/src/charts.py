"""Четыре графика Matplotlib. Результаты сохраняются в папку charts/."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from analysis import MIN_BRAND_ROWS, MIN_YEAR_ROWS, count_by, mean_by
from load_data import ROOT, load_cars, only_priced

CHARTS = ROOT / "charts"
CHARTS.mkdir(exist_ok=True)
COLOR = "#2a6f97"


def save(fig, name):
    fig.savefig(CHARTS / name, dpi=160, bbox_inches="tight")
    plt.close(fig)
    print("Сохранён график:", f"charts/{name}")


def line_by_year(cars):
    avg = mean_by(cars, "year", "price", MIN_YEAR_ROWS)
    years = sorted(avg)
    values = [avg[y] for y in years]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(years, values, marker="o", color=COLOR)
    ax.set_title("Средняя цена автомобиля по году выпуска")
    ax.set_xlabel("Год выпуска")
    ax.set_ylabel("Средняя цена, $")
    ax.grid(alpha=0.3)
    save(fig, "price_by_year.png")


def bars_by_brand(cars):
    avg = mean_by(cars, "brand", "price", MIN_BRAND_ROWS)
    brands = sorted(avg, key=avg.get, reverse=True)
    values = [avg[b] for b in brands]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(brands, values, color=COLOR)
    ax.set_ylim(bottom=0)  # столбцы всегда начинаются с нуля
    ax.set_title(f"Средняя цена по маркам (марки с {MIN_BRAND_ROWS}+ объявлениями)")
    ax.set_xlabel("Марка")
    ax.set_ylabel("Средняя цена, $")
    save(fig, "price_by_brand.png")


def histogram_price(prices):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(prices, bins=30, color=COLOR, edgecolor="white")
    ax.axvline(prices.mean(), color="crimson", linestyle="--",
               label=f"Среднее: {prices.mean():,.0f} $".replace(",", " "))
    ax.set_title("Распределение цен автомобилей")
    ax.set_xlabel("Цена, $")
    ax.set_ylabel("Количество объявлений")
    ax.legend()
    save(fig, "price_histogram.png")


def scatter_mileage_price(mileage, prices):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(mileage, prices, s=8, alpha=0.4, color=COLOR)
    ax.set_title("Пробег и цена автомобиля")
    ax.set_xlabel("Пробег, мили")
    ax.set_ylabel("Цена, $")
    ax.grid(alpha=0.3)
    save(fig, "mileage_vs_price.png")


def main():
    cars = only_priced(load_cars()[0])
    prices = np.array([c["price"] for c in cars])
    mileage = np.array([c["mileage"] for c in cars])
    line_by_year(cars)
    bars_by_brand(cars)
    histogram_price(prices)
    scatter_mileage_price(mileage, prices)


if __name__ == "__main__":
    main()
