'''
Практическое задание: Работа с CSV-файлами.
Раздел курса 4.2.

Проверяет на знания:
1. csv.reader — чтение CSV-строк как списков
2. csv.DictReader — чтение строк как словарей
3. csv.DictWriter — запись словарей в CSV
4. writeheader() и writerow()
5. Параметры delimiter и quotechar
6. Группировка данных через словарь (setdefault)
7. Сортировка по нескольким ключам
8. Динамический выбор ключа сортировки (строка/число)
9. Преобразование данных в словарь колонок
'''

# =============================================================================
# Задача 1: Чтение CSV с разделителем ;
# Описание: csv.reader читает строки, разбивая по delimiter=';'.
# text.splitlines() разбивает текст на строки для reader.
# Каждая строка выводится как список.
# =============================================================================
import csv

with open('grades.csv', encoding='utf-8') as csv_file:
    # считываем содержимое файла
    text = csv_file.read()
    # создаем reader объект и указываем в качестве разделителя символ ;
    rows = csv.reader(text.splitlines(), delimiter=';')
    # выводим каждую строку
    for row in rows:
        print(row)


# =============================================================================
# Задача 2: Запись CSV через DictWriter
# Описание: DictWriter пишет словари, ориентируясь на fieldnames.
# writeheader() пишет заголовок из fieldnames.
# writerow() пишет строку из словаря (ключи должны совпадать с fieldnames).
# newline='' — чтобы избежать лишних пустых строк.
# =============================================================================
import csv

with open('writing_test.csv', 'w', encoding='utf-8', newline='') as csv_file:
    # создаем writer объект и указываем названия столбцов
    writer = csv.DictWriter(csv_file, fieldnames=['first_col', 'second_col'])
    # записываем первую строку с названиями столбцов
    writer.writeheader()
    # записываем строку с данными
    writer.writerow({'first_col': 'value1', 'second_col': 'value2'})


# =============================================================================
# Задача 3: Фильтрация строк по условию
# Описание: DictReader читает строки как словари. Доступ по ключам (названия столбцов).
# int() для сравнения чисел. Если new_price < old_price — выводим name.
# =============================================================================
import csv

with open('sales.csv', "r", encoding='utf-8', newline='') as csv_file:
    rows = csv.DictReader(csv_file, delimiter=";", quotechar='"')
    
    for row in rows:
        if int(row['new_price']) < int(row['old_price']):
            print(row['name'])


# =============================================================================
# Задача 4: Средняя зарплата по компаниям
# Описание: Собираем зарплаты в словарь (setdefault + append).
# Сортировка компаний по (средняя зарплата, название).
# sorted(stats, key=...) перебирает ключи (компании).
# =============================================================================
import csv

with open('salary_data.csv', 'r', encoding='utf-8', newline='') as csv_file:
    reader = csv.DictReader(csv_file, delimiter=";")
    
    stats = {}
    for row in reader:
        stats.setdefault(row['company_name'], []).append(int(row['salary']))
        
companies = sorted(stats, key=lambda c: (sum(stats[c]) / len(stats[c]), c))
    
for company in companies:
    print(company)


# =============================================================================
# Задача 5: Сортировка по столбцу (строка или число)
# Описание: csv.reader читает строки как списки строк. n — номер столбца (1-3).
# Если n == 0 (первый столбец) — сортируем как строки.
# Иначе — как int. ",".join(row) склеивает обратно.
# =============================================================================
import csv

n = int(input()) - 1

with open('deniro.csv', 'r', encoding='utf-8', newline='') as file:
    rows = list(csv.reader(file))
    
    if n == 0:
        rows.sort(key=lambda row: row[n])
    else:
        rows.sort(key=lambda row: int(row[n]))
        
    for row in rows:
        print(",".join(row))


# =============================================================================
# Задача 6: Словарь колонок из CSV (csv_columns)
# Описание: DictReader читает строки как словари. result — словарь колонок.
# Для каждой строки и каждой пары (key, value) добавляем value в список колонки.
# result.get(key, []) + [value] — добавление в список (или создание нового).
# =============================================================================
import csv

def csv_columns(filename):
    result = {}
    
    with open(filename, 'r', encoding='utf-8', newline='') as file:
        rows = csv.DictReader(file, delimiter=",")
        
        for row in rows:
            for key, value in row.items():
                result[key] = result.get(key, []) + [value]
        
        return result