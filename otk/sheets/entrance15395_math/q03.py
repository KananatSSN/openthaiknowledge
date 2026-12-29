"""ข้อ 3 — y > 0 is needed: y = 1 for x ≤ 0 and y² − x² = 1 for x > 0, the upper half only.

``check`` tests the points of the four pictures in the equation."""
from math import sqrt

PARAMS = {'swap': False}                        # x and y exchanged
ANSWER = '1'
VARIANTS = [{'swap': True}]


def solve(swap=False):
    return 'ไม่มี' if swap else '1'


def check(swap=False):
    def on(x, y):
        u, v = (x, y) if swap else (y, x)
        return abs((u + abs(u)) ** 2 - (v + abs(v)) ** 2 - 4) < 1e-9

    def up(x):
        return {1.0} if x <= 0 else {sqrt(1 + x * x)}
    pics = (up, lambda x: {1.0} if x <= 0 else {sqrt(x * x - 1)} if x >= 1 else set(),
            lambda x: up(x) | ({-1.0} if x <= 0 else set()), lambda x: up(x) | {-y for y in up(x)})
    X = [k / 4 for k in range(-12, 13)]
    ok = []
    for i, g in enumerate(pics, 1):
        if all(on(x, y) == (y in g(x)) for x in X for q in pics for y in q(x)):
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
