"""ข้อ 3 — 15 + 30 + 31 + 24 = 100 days, 14 weeks and 2 days. The answer is the option number (Monday, Saturday, Wednesday, Friday, Sunday).

``check`` goes day by day; e is the day in June."""
PARAMS = {'e': 24}
ANSWER = 3
VARIANTS = [{'e': 26}]


def solve(e=24):
    return ('Mon', 'Sat', 'Wed', 'Fri', 'Sun').index(('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')[(15 + 30 + 31 + e) % 7]) + 1


def check(e=24):
    length = {3: 31, 4: 30, 5: 31, 6: 30}
    day, month, week = 16, 3, 0
    while (day, month) != (e, 6):
        day, week = day + 1, (week + 1) % 7
        if day > length[month]:
            day, month = 1, month + 1
    return {0: 1, 5: 2, 2: 3, 4: 4, 6: 5}.get(week)

