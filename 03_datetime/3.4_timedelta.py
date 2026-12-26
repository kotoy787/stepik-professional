'''
Практическое задание: Тип данных timedelta.
Раздел курса 3.4.

Проверяет на знания:
1. Создание timedelta (weeks, days, hours, minutes, seconds)
2. Сложение/вычитание с datetime и date
3. Разница между датами (.days)
4. Форматирование через strftime
5. Секунды с начала суток
6. Количество воскресений в году (weekday() == 6)
7. Накопление дат через цикл
'''

# =============================================================================
# Задача 1: Прибавление timedelta к datetime
# Описание: timedelta(weeks=1, hours=12) — 1 неделя 12 часов.
# dt + timedelta → новый datetime. strftime выводит результат.
# =============================================================================
from datetime import datetime, timedelta

dt = datetime(2021, 11, 4, 13, 6) + timedelta(weeks=1, hours=12)

print(dt.strftime('%d.%m.%Y %H:%M:%S'))


# =============================================================================
# Задача 2: Разница между датами
# Описание: birthday - today → timedelta. .days — количество дней.
# =============================================================================
from datetime import date, timedelta

today = date(2021, 11, 4)
birthday = date(2022, 10, 6)

days = birthday - today

print(days.days)


# =============================================================================
# Задача 3: Предыдущая и следующая даты
# Описание: d - timedelta(days=1) — предыдущий день, d + timedelta(days=1) — следующий.
# =============================================================================
from datetime import datetime, timedelta

d = datetime.strptime(input(), "%d.%m.%Y")

print((d - timedelta(days=1)).strftime("%d.%m.%Y"))
print((d + timedelta(days=1)).strftime("%d.%m.%Y"))


# =============================================================================
# Задача 4: Секунды с начала суток
# Описание: hour * 3600 + minute * 60 + second — общее количество секунд.
# =============================================================================
from datetime import datetime

dt = datetime.strptime(input(), "%H:%M:%S")
seconds = dt.hour * 3600 + dt.minute * 60 + dt.second
print(seconds)


# =============================================================================
# Задача 5: Прибавление секунд к времени
# Описание: timedelta(seconds=n) — сдвиг на n секунд.
# dt + seconds → новый datetime, strftime выводит время.
# =============================================================================
from datetime import datetime, timedelta

dt = datetime.strptime(input(), "%H:%M:%S")
n = int(input())
seconds = timedelta(seconds=n)
print((dt + seconds).strftime("%H:%M:%S"))


# =============================================================================
# Задача 6: Количество воскресений в году
# Описание: start = 1 января, end = 31 декабря. days = разница + 1.
# Цикл по всем дням: если weekday() == 6 (воскресенье) — увеличиваем счётчик.
# =============================================================================
from datetime import date, timedelta

def num_of_sundays(year):
    start = date(year, 1, 1)
    end = date(year, 12, 31)
    days = (end - start).days + 1
    
    count = sum(1 for i in range(days) if (start + timedelta(days=i)).weekday() == 6)
    
    return count


# =============================================================================
# Задача 7: Накопление дат с увеличивающимся шагом
# Описание: Первая дата — исходная, потом +2, +3, ..., +10 дней.
# dt += timedelta(days=i) — накопление. Всего 10 дат.
# =============================================================================
from datetime import timedelta, datetime

dt = datetime.strptime(input(), "%d.%m.%Y")

for i in range(2, 12):
    print(dt.strftime("%d.%m.%Y"))
    dt += timedelta(days=i)
    
    
# =============================================================================
# Задача 8: Количество дней между соседними датами
# Описание: На вход подаётся строка с датами через пробел. Нужно вывести список
# неотрицательных чисел — количество дней между соседними датами.
# Если дат меньше двух — вывести пустой список.
# Используется: strptime, list comprehension, abs(), range(len(dates) - 1), .days.
# =============================================================================
from datetime import datetime, timedelta

dates = [datetime.strptime(date, "%d.%m.%Y") for date in input().split()]

if len(dates) < 2:
    print([])
else:
    res = [abs((dates[i + 1] - dates[i]).days) for i in range(len(dates) - 1)]
    print(res)


# =============================================================================
# Задача 9: Заполнение пропущенных дат (fill_up_missing_dates)
# Описание: Принимает список строк с датами. Возвращает список всех дат
# в диапазоне от минимальной до максимальной включительно (с шагом 1 день).
# Используется: strptime, min(), max(), while, timedelta(days=1), strftime.
# =============================================================================
from datetime import datetime, timedelta

def fill_up_missing_dates(dates):
    dt = [datetime.strptime(date, "%d.%m.%Y") for date in dates]
    start = min(dt)
    end = max(dt)
    res = []
    
    current = start 
    while current <= end:
        res.append(current.strftime("%d.%m.%Y"))
        current += timedelta(days=1)
        
    return res


# =============================================================================
# Задача 10: Интервалы занятий (45 минут + 10 минут перерыв)
# Описание: На вход подаётся время начала и конца (HH:MM).
# Нужно вывести все 45-минутные интервалы, которые помещаются в этот диапазон,
# с 10-минутным перерывом между ними.
# Используется: strptime, timedelta(minutes=45/10), while, strftime("%H:%M").
# =============================================================================
from datetime import datetime, time, timedelta

start = datetime.strptime(input(), "%H:%M")
end = datetime.strptime(input(), "%H:%M")

duration = timedelta(minutes=45)
break_time = timedelta(minutes=10)
step = duration + break_time

current = start
while current + duration <= end:
    print(f"{current.strftime('%H:%M')} - {(current + duration).strftime('%H:%M')}")
    current += step