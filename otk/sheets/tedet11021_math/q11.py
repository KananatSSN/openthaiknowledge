"""ข้อ 11 — 10 · 5.

``check`` puts in numbers for the triangle; b is the second quotient."""
PARAMS = {'b': 5}
ANSWER = 50
VARIANTS = [{'b': 6}]


def solve(b=5):
    return 10 * b


def check(b=5):
    values = set()
    for triangle in range(1, 20):
        diamond = next(x for x in range(1, 999) if x == b * triangle)
        circle = sum(diamond for _ in range(10))
        values.add(circle / triangle)
    return values.pop() if len(values) == 1 else None

