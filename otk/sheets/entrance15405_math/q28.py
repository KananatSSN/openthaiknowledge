"""ข้อ 28 — L₁ has slope −3/2, so L₂ is y = (2/3)(x − 1).

``check`` finds c with a zero dot product."""
from fractions import Fraction as F

PARAMS = {'x': 1}                               # L₂ passes through (x, 0)
ANSWER = F(-2, 3)
VARIANTS = [{'x': -1}]


def solve(x=1):
    m = -1 / F(-3 - 0, 0 + 2)
    return -m * x


def check(x=1):
    # (2, −3) runs along L₁ and (x, −c) along L₂: 2x + 3c = 0
    r = [F(k, 6) for k in range(-30, 31) if 2 * x + 3 * F(k, 6) == 0]
    return r[0] if len(r) == 1 else None
