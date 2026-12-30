"""ข้อ 28 — Half of 100 + 4.

``check`` uses coordinates with several places of the corners; a and b are the shifts of 2 cm."""
from fractions import Fraction

PARAMS = {'a': 2, 'b': 2}
ANSWER = 52
VARIANTS = [{'a': 4, 'b': 2}]


def solve(a=2, b=2):
    return Fraction(10 * 10 + a * b, 2)


def check(a=2, b=2):
    areas = set()
    for t in range(1, 10 - a):
        for r in range(1, 10 - b):
            # corners on the top, on the right, at the bottom and on the left, y downwards
            p = [(t, 0), (10, r), (t + a, 10), (0, r + b)]
            areas.add(abs(sum(u * z - v * w for (u, v), (w, z) in zip(p, p[1:] + p[:1]))) / 2)
    assert len(areas) == 1
    return areas.pop()

