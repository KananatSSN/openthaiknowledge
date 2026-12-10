"""ข้อ 20 — 405 years are 9 half-lives, so there were 1.125 × 2⁹ = 576 g.

The answer is the original mass. ``check`` doubles back half-life by half-life."""

from fractions import Fraction

PARAMS = {'now': (9, 8), 'age': 405, 'half': 45}
ANSWER = 576
VARIANTS = [{'age': 360}, {'half': 81}, {'now': (3, 2)}]


def solve(now=(9, 8), age=405, half=45):
    v = Fraction(*now) * 2 ** (age // half)
    assert age % half == 0
    return int(v) if v.denominator == 1 else float(v)


def check(now=(9, 8), age=405, half=45):
    m, t = now[0] / now[1], 0
    while t < age:
        m *= 2
        t += half
    return int(round(m)) if abs(m - round(m)) < 1e-9 else m
