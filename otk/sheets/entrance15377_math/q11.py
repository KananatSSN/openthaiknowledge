"""ข้อ 11 — negative x always satisfies it; for x > 0, |x − 1| ≤ kx means x ≥ 1/(k + 1); 0 is left out.

``check`` tests fine fractions."""
from fractions import Fraction as F

PARAMS = {'k': 2}
ANSWER = '[0, 1/3)'
VARIANTS = [{'k': 3}, {'k': 1}]


def solve(k=2):
    return f'[0, {F(1, k + 1)})'


def check(k=2):
    step = F(1, 60)
    out = [i * step for i in range(-300, 301) if i == 0 or not abs(i * step - 1) / (k * i * step) <= 1]
    assert out == [out[0] + i * step for i in range(len(out))]
    return f'[{out[0]}, {out[-1] + step})'
