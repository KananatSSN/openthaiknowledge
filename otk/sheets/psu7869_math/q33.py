"""ข้อ 33 — their meetings repeat every 3 and every 4 days, together every 12 days from 1 March. 1 August is day 153 and 31 August
day 183; the last multiple of 12 is 180, i.e. 28 August.

The answer is the August date. ``check`` walks the calendar."""

PARAMS = {'c1': 3, 'c2': 4}
ANSWER = 28
VARIANTS = [{'c2': 5}, {'c1': 2}, {'c1': 6, 'c2': 4}]


def solve(c1=3, c2=4):
    from math import lcm
    L = lcm(c1, c2)
    start = 31 + 30 + 31 + 30 + 31                  # days from 1 March to 1 August
    last = (start + 30) // L * L
    return last - start + 1 if last >= start else None


def check(c1=3, c2=4):
    months = [("Mar", 31), ("Apr", 30), ("May", 31), ("Jun", 30), ("Jul", 31), ("Aug", 31)]
    day, out = 0, None
    for name, n in months:
        for d in range(1, n + 1):
            if day % c1 == 0 and day % c2 == 0 and name == "Aug":
                out = d
            day += 1
    return out
