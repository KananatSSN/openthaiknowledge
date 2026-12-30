"""ข้อ 11 — A plane meets each of the five faces in at most one segment, so a section has at most 5 sides. The answer is the option number.

``check`` cuts a pyramid with many planes and counts the sides; sides are the numbers of sides in the options."""
from itertools import product

PARAMS = {'sides': (6, 4, 4, 3)}
ANSWER = 1
VARIANTS = [{'sides': (3, 4, 6, 4)}]


def solve(sides=(6, 4, 4, 3)):
    return next(k for k, n in enumerate(sides, 1) if n > 5)


def check(sides=(6, 4, 4, 3)):
    base = [(0, 0, 0), (4, 0, 0), (4, 4, 0), (0, 4, 0)]
    top = (2, 2, 4)
    edges = [(base[i], base[i - 1]) for i in range(4)] + [(p, top) for p in base]
    seen = set()
    for a, b, c, d in product(range(-3, 4), range(-3, 4), range(-3, 4), (-3.3, -1.7, 1.1, 2.3, 5.9)):
        s = [(a * p[0] + b * p[1] + c * p[2] - d) * (a * q[0] + b * q[1] + c * q[2] - d) for p, q in edges]
        if all(s):
            seen.add(sum(v < 0 for v in s))
    assert seen == {0, 3, 4, 5}
    return next(k for k, n in enumerate(sides, 1) if n not in seen)

