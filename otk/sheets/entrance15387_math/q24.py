"""ข้อ 24 — −f′ = 3x − 2, so f = −3x²/2 + 2x − ½ and f(1) = 0.

``check`` steps f from 0 and tests the options."""
from math import sqrt

PARAMS = {'f0': (-1, 2)}
ANSWER = '1'
VARIANTS = [{'f0': (7, 2)}]
_O = (1, -1, (2 + sqrt(7)) / 3, (2 - sqrt(7)) / 3)


def solve(f0=(-1, 2)):
    c = f0[0] / f0[1]
    return ', '.join(str(i) for i, x in enumerate(_O, 1) if abs(-1.5 * x * x + 2 * x + c) < 1e-9)


def check(f0=(-1, 2)):
    out = []
    for i, x in enumerate(_O, 1):
        n, v = 100, f0[0] / f0[1]
        for k in range(n):                      # exact for a slope that is a line
            v += -(3 * (k + 0.5) * x / n - 2) * x / n
        if abs(v) < 1e-9:
            out.append(str(i))
    return ', '.join(out)
