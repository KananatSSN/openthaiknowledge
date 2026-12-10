"""ข้อ 20 — 85 − 58 − 13 = 27 − 13 = 14 (option 2).

The answer is a − b − c. ``check`` counts down one at a time."""

PARAMS = {'a': 85, 'b': 58, 'c': 13}
ANSWER = 14
VARIANTS = [{'c': 20}, {'a': 90}, {'a': 70, 'b': 25, 'c': 30}]


def solve(a=85, b=58, c=13):
    return a - b - c


def check(a=85, b=58, c=13):
    v = a
    for _ in range(b + c):
        v -= 1
    return v
