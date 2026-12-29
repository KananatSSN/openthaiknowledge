"""ข้อ 35 — a, b > 0 forces c = −1, a + b = 2 and a − b = 0: f(x) = x² + x − 1 and f(3) = 11.

The printed key adds 5, which belongs to b = −1. ``check`` tries all signs of f(0), f(1), f(−1)."""
PARAMS = {'x': 3}
ANSWER = 11
VARIANTS = [{'x': 4}]


def solve(x=3):
    return x * x + x - 1


def check(x=3):
    hits = []
    for c in (1, -1):
        for u in (1, -1):
            for v in (1, -1):
                a, b = (u + v) / 2 - c, (u - v) / 2
                if a > 0 and b > 0:
                    hits.append(a * x * x + b * x + c)
    assert len(hits) == 1
    return hits[0]
