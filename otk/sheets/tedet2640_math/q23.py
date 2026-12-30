"""ข้อ 23 — 63 days are nine weeks, so Monday again. The answer is the option number.

``check`` counts day by day; e is the day 5 of May."""
PARAMS = {'e': 5}
ANSWER = 1
VARIANTS = [{'e': 8}]


def solve(e=5):
    return ((31 - 3) + 30 + e) % 7 + 1


def check(e=5):
    month, day, name = 3, 3, 1
    while (month, day) != (5, e):
        day += 1
        name = name % 7 + 1
        if day > {3: 31, 4: 30, 5: 31}[month]:
            month, day = month + 1, 1
    return name

