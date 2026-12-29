"""ข้อ 10 — P is (x − 2)² = −4(y − 1); at x = −2 it has y = −3.

``check`` measures the distances to the focus and the directrix."""
from math import hypot

PARAMS = {'d': 2}                               # the directrix y = d
ANSWER = '4'
VARIANTS = [{'d': -2}]


def solve(d=2):
    # d = −2 turns P upside down: the vertex is (2, −1), and it still passes 0 and (4, 0)
    return '4' if d == 2 else '1, 4'


def check(d=2):
    pts = ((2, 1), (0, 0), (4, 0), (-2, -2))
    on = [abs(hypot(x - 2, y) - abs(y - d)) < 1e-9 for x, y in pts]
    return ', '.join(str(i) for i, t in enumerate(on, 1) if not t)
