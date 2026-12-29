"""ข้อ 23 — AD = AB + BC/3, so 3AD = 3AB + BC and ก is false; AD · BC = (−1/2 + 1/3)|BC|² = −|BC|²/6.

``check`` puts the triangle on coordinates."""
from math import sqrt

PARAMS = {'coef': 2, 'dot': -1 / 6}
ANSWER = 'ข'
VARIANTS = [{'coef': 3}, {'dot': 1 / 6}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(coef=2, dot=-1 / 6):
    return _label(coef == 3, abs(dot - (-1 / 2 + 1 / 3)) < 1e-12)


def check(coef=2, dot=-1 / 6):
    a, b, c = (1.3, 0.4 + 3 * sqrt(3)), (-1.7, 0.4), (4.3, 0.4)     # side 6, BC level
    d = b[0] + (c[0] - b[0]) / 3, b[1]
    ab, bc, ad = [tuple(q - p for p, q in zip(s, t)) for s, t in ((a, b), (b, c), (a, d))]
    first = all(abs(3 * x - coef * y - z) < 1e-9 for x, y, z in zip(ad, ab, bc))
    return _label(first, abs(ad[0] * bc[0] + ad[1] * bc[1] - dot * 36) < 1e-9)
