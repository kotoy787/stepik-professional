'''
Практическое задание: Модуль calendar.
Раздел курса 3.7.

Проверяет на знания:
1. calendar.isleap(year) — проверка високосности
2. calendar.month_abbr / month_name — сокращения и полные названия месяцев
3. calendar.month(year, month) — календарь месяца
4. calendar.weekday(year, month, day) — день недели даты
5. calendar.day_name — названия дней недели
6. calendar.monthrange(year, month) — количество дней в месяце
7. datetime + timedelta для генерации списка дат
8. Поиск третьего четверга месяца
9. Перебор дней года с проверкой weekday()
'''

# =============================================================================
# Задача 1: Проверка високосности года
# Описание: calendar.isleap(year) возвращает True, если год високосный.
# =============================================================================
import calendar

n = int(input())

for _ in range(n):
    year = int(input())
    print(calendar.isleap(year))


# =============================================================================
# Задача 2: Вывод календаря на месяц
# Описание: month_abbr — сокращения месяцев (Jan, Feb, ...).
# list(calendar.month_abbr).index(month_name) даёт номер месяца (1-12).
# calendar.month(year, month) возвращает строку с календарём.
# =============================================================================
import calendar

year, month_name = input().split()
year = int(year)

month = list(calendar.month_abbr).index(month_name)

print(calendar.month(year, month))


# =============================================================================
# Задача 3: День недели по дате
# Описание: calendar.weekday(year, month, day) возвращает номер дня недели (0-6).
# calendar.day_name — список полных названий (Monday, ..., Sunday).
# =============================================================================
import calendar

year, month, day = map(int, input().split("-"))
weekend = list(calendar.day_name)

print(weekend[calendar.weekday(year, month, day)])


# =============================================================================
# Задача 4: Количество дней в месяце (числом)
# Описание: monthrange(year, month) возвращает кортеж
# (первый день недели, количество дней). Берём [1].
# =============================================================================
import calendar

year, month = map(int, input().split())

days = calendar.monthrange(year, month)

print(days[1])


# =============================================================================
# Задача 5: Количество дней в месяце (по названию)
# Описание: month_name — полные названия месяцев.
# .index(month_name) даёт номер месяца. Дальше monthrange[1].
# =============================================================================
import calendar 

year, month_name = input().split()
year = int(year)

month = list(calendar.month_name).index(month_name)
days = calendar.monthrange(year, month)
print(days[1])


# =============================================================================
# Задача 6: Список всех дат месяца
# Описание: Получаем номер месяца из названия, узнаём количество дней.
# Список дат через date(year, month, day) для day от 1 до days.
# =============================================================================
from datetime import date, timedelta
import calendar

def get_days_in_month(year, month):
    month_num = list(calendar.month_name).index(month)
    days = calendar.monthrange(year, month_num)[1]
    
    return [date(year, month_num, day) for day in range(1, days + 1)]


# =============================================================================
# Задача 7: Список всех понедельников года
# Описание: start = 1 января, days = количество дней в году.
# Цикл range(days): если weekday() == 0 (понедельник) — добавляем в список.
# =============================================================================
from datetime import date, timedelta

def get_all_mondays(year):
    start = date(year, 1, 1)
    end = date(year, 12, 31)
    days = (end - start).days + 1
    
    return [start + timedelta(days=i) for i in range(days) if (start + timedelta(days=i)).weekday() == 0]


# =============================================================================
# Задача 8: Третий четверг каждого месяца
# Описание: first_day = 1-е число месяца.
# (3 - weekday) % 7 — сколько дней до первого четверга.
# + timedelta(days=14) — третий четверг.
# =============================================================================
from datetime import datetime, timedelta

year = int(input())

for month in range(1, 13):
    first_day = datetime(year, month, 1)
    days_until_thursday = (3 - first_day.weekday()) % 7
    first_thursday = first_day + timedelta(days=days_until_thursday)
    third_thursday = first_thursday + timedelta(days=14)
    
    print(third_thursday.strftime("%d.%m.%Y"))