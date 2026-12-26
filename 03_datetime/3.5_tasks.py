'''
Практическое задание: Решение задач (даты и время).
Раздел курса 3.5.

Проверяет на знания:
1. Разница между datetime через timedelta
2. Секунды/минуты через .seconds // 60
3. Перебор дат по годам и месяцам
4. weekday() и определение дня недели
5. Работа с расписанием (timedelta как время)
6. Сравнение времени (до открытия / после закрытия)
7. Перебор диапазона дат с шагом
8. Условия на сумму дня и месяца
9. Словари и поиск минимальной даты
10. rsplit(" ", 1) для отделения последнего элемента
'''

# =============================================================================
# Задача 1: Сумма минут между парами времени
# Описание: Для каждой пары (start, end) парсим время через strptime.
# Разница (end - start) — timedelta. .seconds // 60 — минуты.
# =============================================================================
from datetime import date, time, datetime, timedelta

data = [('07:14', '08:46'),
        ('09:01', '09:37'),
        ('10:00', '11:43'),
        ('12:13', '13:49'),
        ('15:00', '15:19'),
        ('15:58', '17:24'),
        ('17:57', '19:21'),
        ('19:30', '19:59')]

minutes = 0

for dt in data:
    start = datetime.strptime(dt[0], "%H:%M")
    end = datetime.strptime(dt[1], "%H:%M")
    minutes += (end - start).seconds // 60
        
print(minutes)


# =============================================================================
# Задача 2: Пятница, 13-е
# Описание: Перебираем все 13-е числа с 1 по 9999 год.
# counts[weekday()] += 1 — увеличиваем счётчик для дня недели.
# Выводим 7 чисел — количество 13-х на каждый день недели.
# =============================================================================
from datetime import date

counts = [0] * 7

for year in range(1, 10000):
    for month in range(1, 13):
        d = date(year, month, 13)
        counts[d.weekday()] += 1
        
print(*counts, sep="\n")


# =============================================================================
# Задача 3: Снова не успел (режим работы магазина)
# Описание: Расписание хранит start/end как timedelta.
# current_time = timedelta(hours=dt.hour, minutes=dt.minute).
# Если до открытия или после закрытия — "Магазин не работает".
# Иначе — минуты до закрытия через (end - current).seconds // 60.
# =============================================================================
from datetime import datetime, timedelta

schedule = {
    'Mon': {'start': timedelta(hours=9), 'end': timedelta(hours=21)},
    'Tue': {'start': timedelta(hours=9), 'end': timedelta(hours=21)},
    'Wed': {'start': timedelta(hours=9), 'end': timedelta(hours=21)},
    'Thu': {'start': timedelta(hours=9), 'end': timedelta(hours=21)},
    'Fri': {'start': timedelta(hours=9), 'end': timedelta(hours=21)},
    'Sat': {'start': timedelta(hours=10), 'end': timedelta(hours=18)},
    'Sun': {'start': timedelta(hours=10), 'end': timedelta(hours=18)}
    }

dt = datetime.strptime(input(), "%d.%m.%Y %H:%M")
current_time = timedelta(hours=dt.hour, minutes=dt.minute)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
today = days[dt.weekday()]

if current_time < schedule[today]["start"] or current_time >= schedule[today]["end"]:
    print("Магазин не работает")
else:
    print((schedule[today]["end"] - current_time).seconds // 60)


# =============================================================================
# Задача 4: Самое понятное условие
# Описание: Сначала ищем первую дату с нечётной суммой (day + month).
# Потом идём с шагом 3 дня. Выводим, если день недели не 0 (пн) и не 3 (чт).
# =============================================================================
from datetime import datetime, timedelta

start = datetime.strptime(input(), "%d.%m.%Y")
end = datetime.strptime(input(), "%d.%m.%Y")

current = start
while (current.day + current.month) % 2 == 0:
    current += timedelta(days=1)
    
while current <= end:
    if current.weekday() not in (0, 3):
        print(current.strftime("%d.%m.%Y"))
              
    current += timedelta(days=3)


# =============================================================================
# Задача 5: Самый старший сотрудник (и количество с той же датой)
# Описание: rsplit(" ", 1) отделяет дату от имени.
# Для каждого сотрудника храним минимальную дату (если повторяется).
# min_date = min(res.values()) — самая ранняя дата.
# people — список имён с этой датой. Если один → имя, если >1 → количество.
# =============================================================================
from datetime import datetime

n = int(input())
res = {}

for _ in range(n):
    employee, birthday = input().rsplit(" ", 1)
    birthday = datetime.strptime(birthday, "%d.%m.%Y")
    
    if employee not in res or birthday < res[employee]:
        res[employee] = birthday
    
min_date = min(res.values())
people = [name for name, date in res.items() if date == min_date]

if len(people) == 1:
    print(min_date.strftime("%d.%m.%Y"), people[0])
else:
    print(min_date.strftime("%d.%m.%Y"), len(people))
    

# =============================================================================
# Задача 6: Самые частые дни рождения
# Описание: Считаем количество сотрудников, родившихся в один и тот же день.
# people[dt] = people.get(dt, 0) + 1 — накапливаем счётчик для каждой даты.
# max_dates = max(people.values()) — находим максимальную частоту появления.
# sorted(people.items()) — сортируем даты по возрастанию для корректного вывода.
# Выводим все даты, у которых частота совпадает с максимальной.
# =============================================================================
from datetime import datetime

n = int(input())
people = {}

for _ in range(n):
    employee, birthday = input().rsplit(" ", 1)
    dt = datetime.strptime(birthday, "%d.%m.%Y")
    people[dt] = people.get(dt, 0) + 1
    
max_dates = max(people.values())
for birthday, count in sorted(people.items()):
    if count == max_dates:
        print(birthday.strftime("%d.%m.%Y"))


# =============================================================================
# Задача 7: Ближайший день рождения (и самый молодой из них)
# Описание: Находим сотрудников, у которых день рождения в течение следующих 8 дней.
# age = today.year - birth.year ... — корректно вычисляем возраст.
# bday = birth.replace(year=today.year) — переносим дату рождения на текущий год.
# if bday < today: bday = bday.replace(year=today.year + 1) — если день рождения уже прошёл,
# берём следующий год, чтобы найти ближайший будущий праздник.
# if today < bday < (today + timedelta(days=8)) — фильтр по интервалу 8 дней.
# youngest = min(candidates, key=lambda x: x[1]) — выбираем самого молодого среди кандидатов.
# Если кандидатов нет, выводим сообщение об отсутствии планируемых дней рождения.
# =============================================================================
from datetime import datetime, timedelta

today = datetime.strptime(input(), "%d.%m.%Y")
n = int(input())
peoples = {}

for _ in range(n):
    employee, date = input().rsplit(" ", 1)
    birth = datetime.strptime(date, "%d.%m.%Y")
    
    age = today.year - birth.year
    if (today.month, today.day) < (birth.month, birth.day):
        age -= 1
        
    peoples[employee] = [age, birth]
    
candidates = []
for people, info in peoples.items():
    birth = info[1]
    
    bday = birth.replace(year=today.year)
    if bday < today:
        bday = bday.replace(year=today.year + 1)
    
    if today < bday < (today + timedelta(days=8)):
        candidates.append((people, info[0]))
        
if candidates:
    youngest = min(candidates, key=lambda x: x[1])
    print(youngest[0])
else:
    print("Дни рождения не планируются")
    
    
# =============================================================================
# Задача 8: FAKE NEWS (До выхода курса осталось...)
# Раздел 3.5 (решение задач с датами).
# Описание: На вход подаётся текущая дата и время. Нужно вывести, сколько времени
# осталось до выхода курса (08.11.2022 12:00). Если дата >= 08.11.2022 12:00 —
# вывести "Курс уже вышел!".
# Используется: strptime, datetime, timedelta, choose_plural (склонения),
# diff.days, diff.seconds // 3600, (diff.seconds % 3600) // 60.
# =============================================================================
from datetime import datetime

def choose_plural(amount, declensions):
    if 11 <= amount % 100 <= 14:
        return f"{amount} {declensions[2]}"
    
    last_digit = amount % 10
    
    if last_digit == 1:
        return f"{amount} {declensions[0]}"
    elif 2 <= last_digit <= 4:
        return f"{amount} {declensions[1]}"
    else:
        return f"{amount} {declensions[2]}"
    
release = datetime(2022, 11, 8, 12)
today = datetime.strptime(input(), "%d.%m.%Y %H:%M")

if today >= release:
    print("Курс уже вышел!")
else:
    diff = release - today
    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    
    day_str = choose_plural(days, ("день", "дня", "дней"))
    hour_str = choose_plural(hours, ("час", "часа", "часов"))
    minute_str = choose_plural(minutes, ("минута", "минуты", "минут"))
                               
    if days > 0:
        if hours > 0:
            print(f"До выхода курса осталось: {day_str} и {hour_str}")
        else:
            print(f"До выхода курса осталось: {day_str}")
    else:
        if hours > 0:
            if minutes > 0:
                print(f"До выхода курса осталось: {hour_str} и {minute_str}")
            else:
                print(f"До выхода курса осталось: {hour_str}")
        else:
            print(f"До выхода курса осталось: {minute_str}")
                  
