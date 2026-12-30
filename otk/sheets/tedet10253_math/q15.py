"""ข้อ 15 — Six like apples.

``check`` tries both numbers; n is the size of the class."""
PARAMS = {'n': 30}
ANSWER = 1
VARIANTS = [{'n': 33}]


def solve(n=30):
    return n - 14 - 7 - (7 + 1)


def check(n=30):
    good = [m for m in range(n) for a in range(n) if 14 + 7 + a + m + 2 == n and a + 2 == 7 + 1]
    return good[0] if len(good) == 1 else None

