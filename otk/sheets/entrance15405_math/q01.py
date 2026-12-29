"""ข้อ 1 — (2 sin x − 1)(sin x − 2) = 0, so x = π/6 and 5π/6, with the sum π and the product 5π²/36.

``check`` puts the two angles into the options."""
from math import asin, pi, sin

PARAMS = {'m': 5}                               # 2 sin x − m + 2 cosec x
ANSWER = '3'
VARIANTS = [{'m': 4}]
_O = ((36, 24, -5), (36, -24, -5), (36, -36, 5), (36, 36, 5), (18, -9, 1))


def solve(m=5):
    s = (m - (m * m - 16) ** 0.5) / 4
    a = asin(s) / pi
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if abs(-q / p - 1) + abs(r / p - a * (1 - a)) < 1e-9) or 'ไม่มี'


def check(m=5):
    X = [k * pi / 180 for k in range(1, 180) if abs(2 * sin(k * pi / 180) - m + 2 / sin(k * pi / 180)) < 1e-9]
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if len(X) == 2 and all(abs(p * x * x + q * pi * x + r * pi * pi) < 1e-9 for x in X)) or 'ไม่มี'
