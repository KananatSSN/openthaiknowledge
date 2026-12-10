"""ข้อ 21 — √x + √y = 16/(2√2) = 4√2, so √x = 3√2, √y = √2: x = 18, y = 2 and x − y³ = 10.

The answer is x − y³. ``d2`` is (√x − √y)², ``diff`` = x − y. ``check`` searches x, y."""

PARAMS = {'d2': 8, 'diff': 16}
ANSWER = 10
VARIANTS = [{'diff': 24}, {'d2': 2, 'diff': 8}, {'d2': 18, 'diff': 36}]


def solve(d2=8, diff=16):
    import math
    d = math.sqrt(d2)
    s = diff / d
    x, y = ((s + d) / 2) ** 2, ((s - d) / 2) ** 2
    v = x - y ** 3
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v


def check(d2=8, diff=16):
    import math
    for k in range(1, 4000):
        y = k / 4
        x = y + diff
        if abs((math.sqrt(x) - math.sqrt(y)) ** 2 - d2) < 1e-9:
            v = x - y ** 3
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
