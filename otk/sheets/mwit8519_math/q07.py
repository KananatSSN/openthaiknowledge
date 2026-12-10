"""ข้อ 7 — 5 km a day for 3 days, then a rest day: in 4 weeks (28 days, 7 cycles) 7·15 = 105 km (option 2).

The answer is the distance. ``check`` walks day by day.
"""

PARAMS = {"km": 5, "on": 3, "off": 1, "days": 28}
ANSWER = 105
VARIANTS = [{"days": 30}, {"on": 5, "off": 2}, {"km": 3, "days": 10}]


def solve(km=5, on=3, off=1, days=28):
    full, rest = divmod(days, on + off)
    return km * (full * on + min(rest, on))


def check(km=5, on=3, off=1, days=28):
    return sum(km for d in range(days) if d % (on + off) < on)
