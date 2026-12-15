"""Расчёты по CSV: печатает результаты и записывает их в results/answers.txt."""
from load_data import ROOT, load_cars, only_priced

CURRENT_YEAR = 2020          # самый новый год выпуска в файле
MIN_BRAND_ROWS = 20          # марки с меньшим числом объявлений не сравниваем
MIN_YEAR_ROWS = 10           # годы с меньшим числом объявлений не показываем
ANSWERS_PATH = ROOT / "results" / "answers.txt"


# ---------- небольшие функции ----------
def total(values):
    s = 0
    for v in values:
        s += v
    return s


def mean(values):
    return total(values) / len(values) if values else 0


def median(values):
    s = sorted(values)
    n = len(s)
    if n == 0:
        return 0
    mid = n // 2
    return s[mid] if n % 2 else (s[mid - 1] + s[mid]) / 2


def group_values(cars, key, value):
    """{категория: [значения]} - например, цены по маркам."""
    groups = {}
    for car in cars:
        groups.setdefault(car[key], []).append(car[value])
    return groups


def count_by(cars, key):
    counts = {}
    for car in cars:
        counts[car[key]] = counts.get(car[key], 0) + 1
    return counts


def mean_by(cars, key, value, min_rows=1):
    """Среднее значение по категориям (только категории с достаточным числом строк)."""
    return {k: mean(v) for k, v in group_values(cars, key, value).items() if len(v) >= min_rows}


def top_key(d):
    best = None
    for k, v in d.items():
        if best is None or v > d[best]:
            best = k
    return best


def annual_mileage(car):
    """Новое число, которого нет в CSV: средний пробег в год = пробег / (возраст + 1)."""
    age = CURRENT_YEAR - car["year"]
    return car["mileage"] / (age + 1)


def fmt(x, digits=0):
    """12345.6 -> '12 346' (пробел как разделитель тысяч)."""
    return f"{x:,.{digits}f}".replace(",", " ")


# ---------- основной расчёт ----------
def build_answers():
    all_cars, broken = load_cars()
    cars = only_priced(all_cars)
    prices = [c["price"] for c in cars]
    lines = []

    # 1. Количество строк
    lines.append(f"Строк в файле: {fmt(len(all_cars))}")
    lines.append(f"Не удалось разобрать строк: {broken}")
    lines.append(f"Объявлений с указанной ценой (используются дальше): {fmt(len(cars))}")

    # 2. Среднее / сумма одного числового столбца (цена)
    lines.append(f"Суммарная стоимость всех автомобилей: {fmt(total(prices))} $")
    lines.append(f"Средняя цена: {fmt(mean(prices))} $")
    lines.append(f"Медианная цена: {fmt(median(prices))} $")

    # 3. Категория с самым большим значением
    avg_brand = mean_by(cars, "brand", "price", MIN_BRAND_ROWS)
    best_brand = top_key(avg_brand)
    lines.append(f"Самая дорогая марка в среднем (от {MIN_BRAND_ROWS} объявлений): "
                 f"{best_brand} - {fmt(avg_brand[best_brand])} $")
    counts = count_by(cars, "brand")
    popular = top_key(counts)
    lines.append(f"Самая массовая марка: {popular} - {fmt(counts[popular])} объявлений")
    sums = {b: total(v) for b, v in group_values(cars, "brand", "price").items()}
    richest = top_key(sums)
    lines.append(f"Марка с наибольшей суммарной стоимостью: {richest} - {fmt(sums[richest])} $")

    # 4. Значения по годам
    year_counts = count_by(cars, "year")
    avg_year = mean_by(cars, "year", "price", MIN_YEAR_ROWS)
    lines.append(f"Средняя цена по годам выпуска (годы с {MIN_YEAR_ROWS}+ объявлениями):")
    for y in sorted(avg_year):
        lines.append(f"  {y}: {fmt(avg_year[y])} $ ({year_counts[y]} объявл.)")
    best_year = top_key(avg_year)
    lines.append(f"Год с самой высокой средней ценой: {best_year}")

    # 5. Сравнение двух групп: Ford и Dodge
    for name in ("ford", "dodge"):
        group = [c for c in cars if c["brand"] == name]
        lines.append(f"{name.capitalize()}: {fmt(len(group))} объявл., средняя цена "
                     f"{fmt(mean([c['price'] for c in group]))} $, "
                     f"средний пробег {fmt(mean([c['mileage'] for c in group]))} миль, "
                     f"средний год {mean([c['year'] for c in group]):.1f}")
    ford = mean([c["price"] for c in cars if c["brand"] == "ford"])
    dodge = mean([c["price"] for c in cars if c["brand"] == "dodge"])
    lines.append(f"Разница средних цен Ford и Dodge: {fmt(abs(ford - dodge))} $ "
                 f"({'Ford' if ford > dodge else 'Dodge'} дороже)")
    status = mean_by(cars, "title_status", "price")
    st_counts = count_by(cars, "title_status")
    for s in sorted(status):
        lines.append(f"Статус «{s}»: {fmt(st_counts[s])} объявл., средняя цена {fmt(status[s])} $")

    # 6. Новое число: пробег в год
    per_year = [annual_mileage(c) for c in cars]
    lines.append(f"Средний пробег в год (пробег / (возраст + 1)): {fmt(mean(per_year))} миль")
    return lines


def main():
    lines = build_answers()
    for line in lines:
        print(line)
    ANSWERS_PATH.parent.mkdir(exist_ok=True)
    ANSWERS_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nРезультаты записаны в {ANSWERS_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
