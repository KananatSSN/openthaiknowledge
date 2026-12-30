"""ข้อ 8 — 275 + 16 = 291 days.

``check`` turns the calendar day by day; m is the distance in metres."""
PARAMS = {'m': 42195}
ANSWER = 145
VARIANTS = [{'m': 34920}]


def solve(m=42195):
    return m // (31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 16)


def check(m=42195):
    length = {3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30}
    day, month, days = 1, 3, 1
    while (day, month) != (16, 12):
        day, days = day + 1, days + 1
        if day > length.get(month, 31):
            day, month = 1, month + 1
    return next(p for p in range(1, 999) if p * days == m)

