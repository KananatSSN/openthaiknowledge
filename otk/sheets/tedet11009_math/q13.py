"""ข้อ 13 — (−3/4) · (2/3) ÷ (−1/5) = 5/2 and (−3/4) · (2/3) ÷ (1/4) = −2. The answer is the option number.

``check`` computes all 24 values; f is the first number −1/5."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'f': (-1, 5)}
ANSWER = 3
VARIANTS = [{'f': (-1, 8)}]


def solve(f=(-1, 5)):
    a = Fraction(*f)
    high = Fraction(-1, 2) / a
    return {Fraction(1, 2): 3, Fraction(2): 4}.get(high - 2)


def check(f=(-1, 5)):
    v = (f[0] / f[1], 2 / 3, -3 / 4, 1 / 4)
    out = [x / y * z for x, y, z in permutations(v, 3)]
    s = max(out) + min(out)
    ok = [k for k, o in enumerate((-1.5, -1, 0.5, 2, 2.5), 1) if abs(o - s) < 1e-9]
    return ok[0] if ok else None

