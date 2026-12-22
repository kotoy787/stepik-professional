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