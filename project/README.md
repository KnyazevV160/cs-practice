# Анализ рынка подержанных автомобилей в США

Учебный проект: Python + NumPy + Matplotlib + Yandex DataLens.

**Автор:** Князев Валерий Павлович, группа MM-2 (GitHub: KnyazevV160)

## Данные

`data/source.csv` - открытый набор данных об аукционных продажах подержанных автомобилей в США
(2 499 строк): цена, марка, модель, год выпуска, пробег, статус документов, штат, цвет.
Источник: https://github.com/stat-lu/dataviz/blob/main/data/us_cars.csv

## Исследовательский вопрос

**Как марка, год выпуска и пробег связаны с ценой подержанного автомобиля?**
Какие марки дороже, как меняется цена по годам выпуска и чем отличаются Ford и Dodge?

## Как запустить

```bash
pip install -r requirements.txt
python run_all.py
```

Либо по отдельности:

```bash
python src/analysis.py     # расчёты -> results/answers.txt
python src/numpy_part.py   # блок NumPy -> results/numpy_output.txt
python src/charts.py       # 4 графика -> charts/
```

## Структура

```
├── README.md
├── report.md                 # 5 выводов и ограничение данных
├── run_all.py
├── requirements.txt
├── data/source.csv
├── src/
│   ├── load_data.py          # чтение CSV (модуль csv)
│   ├── analysis.py           # функции подсчёта, запись answers.txt
│   ├── numpy_part.py         # массивы, маска, таблица и срез NumPy
│   └── charts.py             # графики Matplotlib
├── results/
│   ├── answers.txt
│   └── numpy_output.txt
├── charts/                   # линия, столбцы, гистограмма, scatter
└── dashboard/
    ├── LINK.txt              # публичная ссылка на дашборд DataLens
    ├── dashboard.png         # скриншот дашборда
    └── DATALENS_GUIDE.md     # как собран дашборд
```

## Что считает программа

Число строк, сумму и среднюю цену, самую дорогую и самую массовую марку, среднюю цену по годам,
сравнение Ford и Dodge и статусов документов, а также новое число - средний пробег в год
(`пробег / (возраст + 1)`). Объявления с ценой 0 исключаются из расчётов.

## Дашборд

Ссылка на дашборд Yandex DataLens лежит в `dashboard/LINK.txt`, скриншот - в `dashboard/dashboard.png`.
