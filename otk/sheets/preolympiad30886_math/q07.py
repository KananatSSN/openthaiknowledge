"""ข้อ 7 — A product is zero exactly when at least one factor is zero.

The answer lists what holds for every pair in [−n, n] with ab = 0. ``solve`` uses three typical pairs."""

PARAMS = {'n': 3}
ANSWER = 'ง'
VARIANTS = [{'n': 1}, {'n': 5}, {'n': 8}]
RULES = {'ก': lambda a, b: a == 0 and b == 0, 'ข': lambda a, b: a == 0 and b != 0,
         'ค': lambda a, b: a != 0 or b == 0, 'ง': lambda a, b: a == 0 or b == 0}


def solve(n=3):
    return ', '.join(k for k, r in RULES.items() if all(r(a, b) for a, b in ((0, 0), (0, n), (n, 0))))


def check(n=3):
    R = range(-n, n + 1)
    return ', '.join(k for k, r in RULES.items() if all(r(a, b) for a in R for b in R if a * b == 0))
