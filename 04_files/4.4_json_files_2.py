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
11. Чтение CSV-файлов с разделителем ';' через csv.DictReader
12. Построение вложенных словарей (административный округ → район → список)
13. Сохранение исходного порядка элементов при группировке
14. Запись вложенной структуры в JSON-файл с параметрами ensure_ascii=False, indent=3
15. Работа с кодировкой UTF-8 при чтении и записи файлов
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
# Задача 7: Преобразование элементов списка по типу
# Описание: Читаем data.json (список). Для каждого элемента: None — пропустить,
# bool — инвертировать, int — +1, str — добавить "!", list — продублировать,
# dict — добавить {"newkey": None}. Пишем результат в updated_data.json.
# =============================================================================
import json

with open('data.json', 'r', encoding='utf-8') as file, \
     open('updated_data.json', 'w', encoding='utf-8') as json_file:
    data = json.load(file)

    result = []

    for item in data:
        if item is None:
            continue
        elif isinstance(item, bool):
            result.append(not item)
        elif isinstance(item, int):
            result.append(item + 1)
        elif isinstance(item, str):
            result.append(item + "!")
        elif isinstance(item, list):
            result.append(item * 2)
        elif isinstance(item, dict):
            result.append(item | {"newkey": None})

    json.dump(result, json_file)


# =============================================================================
# Задача 9: Выравнивание ключей в списке словарей
# Описание: Читаем people.json (список словарей с разными наборами ключей).
# Собираем все ключи в порядке первого появления (list + set), затем каждому
# словарю добавляем недостающие через setdefault(key, None).
# Пишем в updated_people.json (ensure_ascii=False, indent=3).
# =============================================================================
import json

with open('people.json', 'r', encoding='utf-8') as json_input_file, \
     open('updated_people.json', 'w', encoding='utf-8') as json_output_file:
    data = json.load(json_input_file)

    all_keys = []
    seen = set()
    for item in data:
        for key in item.keys():
            if key not in seen:
                seen.add(key)
                all_keys.append(key)

    for item in data:
        for key in all_keys:
            item.setdefault(key, None)

    json.dump(data, json_output_file, ensure_ascii=False, indent=3)
    
    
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
# Задача 11: Группировка спортивных площадок по округам и районам
# Описание: Читаем playgrounds.csv (разделитель ';'). Собираем вложенный словарь
# admareas: адм. округ → район → список адресов (с сохранением исходного порядка).
# Записываем результат в addresses.json (ensure_ascii=False, indent=3).
# =============================================================================
import json, csv

with open('playgrounds.csv', 'r', encoding='utf-8', newline='') as csv_file, \
     open('addresses.json', 'w', encoding='utf-8') as json_output_file:
    rows = csv.DictReader(csv_file, delimiter=";")

    admareas = {}

    for row in rows:
        admarea = row['AdmArea']
        district = row['District']
        address = row['Address']

        if admarea not in admareas:
            admareas[admarea] = {}

        if district not in admareas[admarea]:
            admareas[admarea][district] = []

        admareas[admarea][district].append(address)

    json.dump(admareas, json_output_file, ensure_ascii=False, indent=3)
    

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
    
    
# =============================================================================
# Задача 15: Район и сеть с максимумом заведений
# Описание: Читаем food_services.json (список заведений). Считаем places:
# район → число заведений. Считаем network_counts: сеть → число заведений
# только для IsNetObject == "да" (название сети — OperatingCompany).
# Выводим "район <район>: <кол-во>" и "<сеть>: <кол-во>".
# =============================================================================
import json

with open('food_services.json', 'r', encoding='utf-8') as json_input_file:
    data = json.load(json_input_file)

    places = {}
    network_counts = {}

    for item in data:
        district = item['District']
        places[district] = places.get(district, 0) + 1

        if item['IsNetObject'] == 'да':
            company = item['OperatingCompany']
            network_counts[company] = network_counts.get(company, 0) + 1

    best_district = max(places, key=lambda key: places[key])
    best_network = max(network_counts, key=lambda key: network_counts[key])

    print(f"район {best_district}: {places[best_district]}")
    print(f"{best_network}: {network_counts[best_network]}")