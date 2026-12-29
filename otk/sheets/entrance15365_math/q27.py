"""ข้อ 27 — ก at z₂ the turn goes the other way, cos(π/3) − i sin(π/3); ข in an equilateral triangle Σz² = Σ products = 6 + 7i.

No triangle has these three products (they fix the squares to add to something else), so ข rests on the identity alone.
``check`` tests both rules on triangles built with the given turn."""
from cmath import exp
from math import pi

PARAMS = {'said': 6 + 7j, 'turn': 1}
ANSWER = 'ข'
VARIANTS = [{'said': 7 + 6j}, {'turn': -1}]
_PRODUCTS = (1 + 1j, 2 + 2j, 3 + 4j)


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(said=6 + 7j, turn=1):
    return _label(turn < 0, sum(_PRODUCTS) == said)


def check(said=6 + 7j, turn=1):
    first = same = True
    for a, b in ((0j, 1 + 0j), (1 + 2j, -3 + 1j), (-2 - 1j, 4j)):
        c = a + (b - a) * exp(1j * pi / 3)
        first = first and abs((c - b) / (a - b) - exp(turn * 1j * pi / 3)) < 1e-9
        same = same and abs(a * a + b * b + c * c - a * b - b * c - c * a) < 1e-9
    total = 0
    for p in _PRODUCTS:
        total += p
    return _label(first, same and total == said)
