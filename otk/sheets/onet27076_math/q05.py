"""ข้อ 5 — 15 and 45 pieces; 10 are left of the first kind, so 20 of the second: 25 eaten.

``check`` eats piece by piece; e is the 5."""
PARAMS = {'e': 5}
ANSWER = 25
VARIANTS = [{'e': 3}]


def solve(e=5):
    return 45 - 2 * (15 - e)


def check(e=5):
    a = next(v for v in range(61) if 3 * v == 60 - v)
    left, eaten = 60 - a, 0
    while left != 2 * (a - e):
        left, eaten = left - 1, eaten + 1
    return eaten

