"""ข้อ 27 — sin(kπ + π/2 + β) = (−1)ᵏ cos β.

``check`` tests whole k."""
from math import cos, pi, sin

PARAMS = {'odd': 1}                             # (2k + odd)π/2
ANSWER = '3'
VARIANTS = [{'odd': 0}]


def solve(odd=1):
    return '3' if odd else '1'


def check(odd=1):
    ok = {'1', '2', '3', '4'}
    for k in range(-3, 4):
        for b in (0.2, 1.1):
            s, v = (-1) ** abs(k), sin((2 * k + odd) * pi / 2 + b)
            for i, x in enumerate((s * sin(b), -s * sin(b), s * cos(b), -s * cos(b)), 1):
                if abs(x - v) > 1e-9:
                    ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
