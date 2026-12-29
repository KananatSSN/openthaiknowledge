"""ข้อ 35 — Against 1: s = 4t − t² comes back after t = 2. Against 2: v = 5 − t is falling at t = 1 but still goes away. Against 3: ln x rises while it bends down.
Against 4: x³ at 0.

``check`` runs these examples."""
from math import log

PARAMS = {'turns': False}                       # 4 also asks that f′ changes its sign
ANSWER = '5'
VARIANTS = [{'turns': True}]


def solve(turns=False):
    return '4' if turns else '5'


def check(turns=False):
    e = 1e-4

    def d(f, x):
        return (f(x + e) - f(x - e)) / (2 * e)
    one = all(d(lambda t: 4 * t - t * t, t) >= -1e-9 for t in (0, 1, 2, 3))
    v = 5 - 1
    two = not (d(lambda t: 5 - t, 1) < 0 < v)   # slowing down, and yet moving away
    three = not (d(log, 1) > 0 and log(1 + 0.1) + log(1 - 0.1) - 2 * log(1) < 0)
    four = True
    for f, x in ((lambda x: x * x, 0), (lambda x: x ** 3, 0), (lambda x: x ** 3 - 3 * x, 1), (lambda x: 5 - x ** 4, 0)):
        if turns and d(f, x - 0.1) * d(f, x + 0.1) > 0:
            continue
        near = [f(x + k / 100) - f(x) for k in (-3, -2, -1, 1, 2, 3)]
        four = four and (all(n > 0 for n in near) or all(n < 0 for n in near))
    return ', '.join(str(i) for i, t in enumerate((one, two, three, four), 1) if t) or '5'
