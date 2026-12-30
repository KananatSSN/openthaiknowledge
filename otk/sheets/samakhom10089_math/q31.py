"""ข้อ 31 — x = √(−y) gives y = −x² for x ≥ 0, one y for each x; the others give two or more: r₁.

``check`` counts the y on a grid for each x; drop leaves the absolute value out of r₄."""
from math import isclose, log, sqrt

PARAMS = {'drop': False}
ANSWER = 'r₁'
VARIANTS = [{'drop': True}]


def solve(drop=False):
    # without the absolute value, x + y = 1 is a line
    return 'r₁, r₄' if drop else 'r₁'


def check(drop=False):
    rel = {'r₁': lambda x, y: y <= 0 and isclose(x, sqrt(-y), abs_tol=1e-9), 'r₂': lambda x, y: x * y == 0,
           'r₃': lambda x, y: y != 0 and isclose(x, log(y * y), abs_tol=1e-9),
           'r₄': lambda x, y: (x + y if drop else abs(x + y)) == 1}
    ys = [k / 4 for k in range(-40, 41)]
    xs = [k / 2 for k in range(-6, 7)]
    good = []
    for name, f in rel.items():
        counts = [sum(f(x, y) for y in ys) for x in xs]
        assert max(counts) > 0
        if max(counts) == 1:
            good.append(name)
    return ', '.join(good)
