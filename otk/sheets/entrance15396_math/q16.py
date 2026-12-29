"""ข้อ 16 — (y + 1)² = −8(x − 2) has focus (0, −1) and directrix x = 4.

``check`` measures both distances at points of the curve."""
from math import hypot

PARAMS = {'d': 4}                               # the line x = d
ANSWER = '3'
VARIANTS = [{'d': 5}]


def solve(d=4):
    return '3' if d == 4 else '2' if d > 4 else None


def check(d=4):
    s = set()
    for k in range(-40, 41):
        y = k / 4
        x = 15 / 8 - y * y / 8 - y / 4
        e = hypot(x, y + 1) - abs(x - d)
        s.add(0 if abs(e) < 1e-9 else 1 if e > 0 else -1)
    return {(0,): '3', (1,): '1', (-1,): '2'}.get(tuple(s), '4')
