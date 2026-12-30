"""ข้อ 29 — 2800 − 2600.

``check`` parks the cars one by one; c is the number of cars."""
PARAMS = {'c': 2800}
ANSWER = 200
VARIANTS = [{'c': 3000}]


def solve(c=2800):
    return c - 26000 // 10


def check(c=2800):
    parked = len(range(0, 26000, 10))
    return sum(1 for _ in range(parked, c))

