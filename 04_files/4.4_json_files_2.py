'''
Практическое задание: Работа с JSON-файлами (Часть 2).
Раздел курса 4.4.

Проверяет на знания:
1. json.dumps() — сериализация Python → JSON-строка
2. Параметры dumps: indent, sort_keys, separators, ensure_ascii, skipkeys
3. json.dump() — запись в файл
4. json.loads() — парсинг JSON-строки
5. json.load() — чтение из файла
6. Обработка json.JSONDecodeError
7. Чтение JSON из sys.stdin
8. Группировка данных в словарь (setdefault)
9. Фильтрация и сортировка словарей
10. Сравнение дат/времени через time
'''

# =============================================================================
# Задача 1: dumps с параметрами
# Описание: indent=3 — отступы, sort_keys=True — сортировка ключей,
# separators=(',', " - ") — разделители (запятая и " - " вместо ": ").
# =============================================================================
import json

countries = {'Monaco': 'Monaco', 'Iceland': 'Reykjavik', 'Kenya': 'Nairobi', 'Kazakhstan': 'Nur-Sultan',
             'Mali': 'Bamako', 'Colombia': 'Bogota', 'Finland': 'Helsinki', 'Costa Rica': 'San Jose',
             'Cuba': 'Havana', 'France': 'Paris', 'Gabon': 'Libreville', 'Liberia': 'Monrovia',
             'Angola': 'Luanda', 'India': 'New Delhi', 'Canada': 'Ottawa', 'Australia': 'Canberra'}

data = json.dumps(countries, indent=3, sort_keys=True, separators=(',', " - "))
print(data)


# =============================================================================
# Задача 2: skipkeys=True (пропуск неподдерживаемых ключей)
# Описание: Ключи-кортежи и frozenset не могут быть ключами JSON.
# skipkeys=True пропускает такие ключи вместо ошибки.
# =============================================================================
import json

words = {
         frozenset(["tap", "telephone"]): ("tæp", "telifəun"),
         "travel": "trævl",
         ("hello", "world"): ("həˈləʊ", "wɜːld"),
         "moonlight": "muːn.laɪt",
         "sunshine": "ˈsʌn.ʃaɪn",
         ("why", "is", "so", "difficult"): ("waɪ", "ɪz", "səʊ", "ˈdɪfɪkəlt"),
         "adventure": "ədˈventʃər",
         "beautiful": "ˈbjuːtɪfl",
         frozenset(["spoon", "block"]): ("spu:n", "blɔk"),
         "bicycle": "baisikl",
         ("pilot", "fly"): ("pailət", "flai")
        }

data_json = json.dumps(words, skipkeys=True)


# =============================================================================
# Задача 3: Запись списка словарей в JSON-файл
# Описание: json.dump(res, file, indent=3) записывает список словарей в файл.
# =============================================================================
import json

club1 = {"name": "FC Byern Munchen", "country": "Germany", "founded": 1900,
         "trainer": "Julian Nagelsmann", "goalkeeper": "M. Neuer", "league_position": 1}

club2 = {"name": "FC Barcelona", "country": "Spain", "founded": 1899,
         "trainer": "Xavier Creus", "goalkeeper": "M. Ter Stegen", "league_position": 7}

club3 = {"name": "FC Manchester United", "country": "England", "founded": 1878,
         "trainer": "Michael Carrick", "goalkeeper": "D. De Gea", "league_position": 8}

res = [club1, club2, club3]
with open('data.json', 'w') as file:
    json_data = json.dump(res, file, indent=3)


# =============================================================================
# Задача 4: ensure_ascii=False (сохранение кириллицы)
# Описание: Без ensure_ascii=False русские буквы превратятся в \uXXXX.
# indent=3 — отступы.
# =============================================================================
import json

specs = {
         'Модель': 'AMD Ryzen 5 5600G',
         'Год релиза': 2021,
         'Сокет': 'AM4',
         'Техпроцесс': '7 нм',
         'Ядро': 'Cezanne',
         'Объем кэша L2': '3 МБ',
         'Объем кэша L3': '16 МБ',
         'Базовая частота': '3900 МГц'
        }

specs_json = json.dumps(specs, ensure_ascii=False, indent=3)
print(specs_json)


# =============================================================================
# Задача 5: Проверка валидности JSON (is_correct_json)
# Описание: try/except json.JSONDecodeError. Если парсинг прошёл — True.
# =============================================================================
import json

def is_correct_json(string):
    try:
        data = json.loads(string)
        return True
    except json.JSONDecodeError:
        return False


# =============================================================================
# Задача 6: Чтение JSON из sys.stdin и вывод пар
# Описание: json.load(sys.stdin) читает JSON из потока.
# Если значение — список, склеиваем через запятую.
# =============================================================================
import sys, json

data = json.load(sys.stdin)

for key, value in data.items():
    if type(value) == list:
        print(f"{key}: {', '.join(map(str, value))}")
    else:
        print(f"{key}: {value}")


# =============================================================================
# Задача 10: Группировка стран по религии
# Описание: Читаем countries.json (список словарей). Собираем res:
# религия → список стран (setdefault + append). Пишем в religion.json.
# =============================================================================
import json

with open('countries.json', 'r') as file, \
     open('religion.json', 'w') as json_file:
    data = json.load(file)
    res = {}
    
    for item in data:
        religion = item['religion']
        country = item['country']
        res.setdefault(religion, []).append(country)
    
    json.dump(res, json_file, indent=3)


# =============================================================================
# Задача 12: JSON → CSV с фильтрацией и сортировкой
# Описание: Читаем students.json. Фильтруем: age >= 18 и progress >= 75.
# Сортируем по name. Пишем в CSV через csv.writer.
# =============================================================================
import json, csv

with open('students.json', 'r', encoding='utf-8') as file, \
     open('data.csv', 'w', encoding='utf-8', newline='') as csv_file:
    data = json.load(file)
    
    filtered = [
        item for item in data 
        if int(item['age']) >= 18 and int(item['progress']) >= 75    
    ]
    
    filtered.sort(key=lambda item: item['name'])
    
    writer = csv.writer(csv_file)
    writer.writerow(['name', 'phone'])
    
    for item in filtered:
        writer.writerow([item['name'], item['phone']])


# =============================================================================
# Задача 13: Выбор бассейна (JSON + datetime)
# Описание: Читаем pools.json. Для каждого бассейна парсим понедельник
# (split('-'), strptime → .time()). Проверяем: start <= 10:00 и end >= 12:00.
# Среди подходящих — max по (Length, Width). Выводим размеры и адрес.
# =============================================================================
from datetime import datetime, time
import json

with open('pools.json', 'r', encoding='utf-8') as file:
    data = json.load(file)
    
    suitable = []
    
    for item in data:
        start_str, end_str = item['WorkingHoursSummer']['Понедельник'].split('-')
        start = datetime.strptime(start_str, "%H:%M").time()
        end = datetime.strptime(end_str, "%H:%M").time()
        
        if start <= time(10, 0) and end >= time(12, 0):
            suitable.append(item)
    
    best = max(suitable, key=lambda x: (x['DimensionsSummer']['Length'], x['DimensionsSummer']['Width']))
    
    print(f"{best['DimensionsSummer']['Length']}x{best['DimensionsSummer']['Width']}")
    print(best['Address'])