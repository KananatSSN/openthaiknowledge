"""ข้อ 20 — the highest reading (30 °C) and the lowest (24 °C) differ by 6 degrees (option 3).

The answer is max − min. ``check`` sorts the readings."""

PARAMS = {'temps': [26, 24, 26, 29, 30]}
ANSWER = 6
VARIANTS = [{'temps': [26, 21, 26, 29, 30]}, {'temps': [26, 24, 26, 33, 30]}, {'temps': [18, 22, 25, 27, 26]}]


def solve(temps=[26, 24, 26, 29, 30]):
    return max(temps) - min(temps)


def check(temps=[26, 24, 26, 29, 30]):
    s = sorted(temps)
    return s[-1] - s[0]
