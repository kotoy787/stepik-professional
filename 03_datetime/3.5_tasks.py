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