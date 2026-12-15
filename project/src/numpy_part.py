"""NumPy-блок: массивы строятся из того же CSV-файла."""
import numpy as np

from load_data import ROOT, load_cars, only_priced

OUT_PATH = ROOT / "results" / "numpy_output.txt"


def main():
    cars = only_priced(load_cars()[0])
    out = []

    # 1. Массив цен
    values = np.array([c["price"] for c in cars])
    out.append(f"values.shape = {values.shape}")
    out.append(f"Среднее = {values.mean():.0f}, максимум = {values.max():.0f}")

    # 2. Булева маска: цены выше средней
    above_average = values[values > values.mean()]
    out.append(f"Цен выше средней: {len(above_average)} из {len(values)}")

    # 3. Таблица из трёх числовых столбцов: цена, пробег, год
    table = np.array([[c["price"], c["mileage"], c["year"]] for c in cars])
    out.append(f"table.shape = {table.shape}")
    out.append("table[:3, :2] (первые три строки, столбцы цена и пробег):")
    out.append(str(table[:3, :2]))

    # 4. Ещё пара операций с NumPy: маска по пробегу и корреляции
    low_mileage = table[table[:, 1] < 50000]
    high_mileage = table[table[:, 1] >= 50000]
    out.append(f"Средняя цена при пробеге < 50 000 миль: {low_mileage[:, 0].mean():.0f} $ "
               f"({len(low_mileage)} авто)")
    out.append(f"Средняя цена при пробеге >= 50 000 миль: {high_mileage[:, 0].mean():.0f} $ "
               f"({len(high_mileage)} авто)")
    corr_mileage = np.corrcoef(table[:, 0], table[:, 1])[0, 1]
    corr_year = np.corrcoef(table[:, 0], table[:, 2])[0, 1]
    out.append(f"Корреляция цена-пробег: {corr_mileage:.2f}")
    out.append(f"Корреляция цена-год выпуска: {corr_year:.2f}")

    text = "\n".join(out)
    print(text)
    OUT_PATH.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
