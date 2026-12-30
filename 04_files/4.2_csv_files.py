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
    

# =============================================================================
# Задача 7: Популярные домены
# Описание: Читаем data.csv (имя, фамилия, email). Пропускаем строки без @
# (заголовок). Для каждого email берём домен (split("@")[1]) и считаем частоту
# через counts.get(domain, 0) + 1. Сортируем по (count, domain) — по возрастанию
# количества, при равенстве — по алфавиту. Записываем в domain_usage.csv.
# =============================================================================
import csv

with open('data.csv', 'r', encoding='utf-8', newline='') as csv_file, \
    open('domain_usage.csv', 'w', encoding='utf-8', newline='') as file:
    rows = csv.reader(csv_file)
    
    counts = {}
    for name, surname, email in rows:
        if '@' not in email:
            continue
        domain = email.split("@")[1]
        counts[domain] = counts.get(domain, 0) + 1
    
    writer = csv.writer(file)
    writer.writerow(['domain', 'count'])
    for domain, count in sorted(counts.items(), key=lambda item: (item[1], item[0])):
        writer.writerow([domain, count])


# =============================================================================
# Задача 8: Wi-Fi Москвы
# Описание: Читаем wifi.csv через DictReader (delimiter=";").
# Суммируем количество точек доступа по районам: res[district] = res.get(...) + int(count).
# Сортируем по (-count, district) — по убыванию количества, при равенстве по алфавиту.
# =============================================================================
import csv

with open('wifi.csv', 'r', encoding='utf-8', newline='') as file:
    rows = csv.DictReader(file, delimiter=";")
    res = {}
    
    for row in rows:
        district = row['district']
        count = int(row['number_of_access_points'])
        res[district] = res.get(district, 0) + count
        
    for district, count in sorted(res.items(), key=lambda item: (-item[1], item[0])):
        print(f"{district}: {count}")


# =============================================================================
# Задача 9: Последний день на «Титанике»
# Описание: Читаем titanic.csv. Для каждого пассажира проверяем:
# survived == "1" и float(age) < 18 (float, потому что возраст бывает дробным).
# Разделяем на males и females, сохраняя порядок чтения (append).
# Выводим сначала мужчин, потом женщин.
# =============================================================================
import csv

with open('titanic.csv', 'r', encoding='utf-8', newline='') as file:
    rows = csv.DictReader(file, delimiter=";")
    
    males = []
    females = []
    
    for row in rows:
        if row['survived'] == "1" and float(row['age']) < 18:
            if row['sex'] == 'male':
                males.append(row['name'])
            else:
                females.append(row['name'])
                
    for name in males:
        print(name)
    for name in females:
        print(name)


# =============================================================================
# Задача 10: Лог с самой свежей датой по email
# Описание: Читаем name_log.csv, пропускаем заголовок (del rows[0]).
# Для каждого email храним (dt, name). Если дата новее — обновляем.
# Сортируем по email (item[0]) и записываем в new_name_log.csv.
# =============================================================================
from datetime import datetime
import csv

with open('name_log.csv', 'r', encoding='utf-8', newline='') as csv_file, \
     open('new_name_log.csv', 'w', encoding='utf-8', newline='') as file:
    rows = list(csv.reader(csv_file))
    del rows[0]
    
    logs = {}
    
    for name, email, dt_str in rows:
        dt = datetime.strptime(dt_str, "%d/%m/%Y %H:%M")
        
        if email not in logs or dt > logs[email][0]:
            logs[email] = (dt, name)
        
    writer = csv.writer(file)
    writer.writerow(['username', 'email', 'dtime'])
    
    for email, (dt, name) in sorted(logs.items(), key=lambda item: item[0]):
        writer.writerow([name, email, dt.strftime("%d/%m/%Y %H:%M")])