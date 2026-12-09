"""ข้อ 29 — with u = x³ − 1, (g ∘ f)′(x) = g′(u)·3x² gives g′(u) = 36·2⁸·u(u² − 2)⁸, so g(2) − g(0) = 512[(u² − 2)⁹]₀² = 2¹⁹.

The answer is g(2) − g(0). ``check`` recovers g′ numerically from (g ∘ f)′ and integrates."""

from fractions import Fraction

PARAMS = {'k': 108, 'top': 2}
ANSWER = 2 ** 19
VARIANTS = [{'k': 54}, {'top': 1}, {'k': 216, 'top': 3}]
TOL = 1e-6


def solve(k=108, top=2):
    c = Fraction(k * 2 ** 8, 3)                       # g′(u) = c·u(u² − 2)⁸
    v = c * (Fraction(top * top - 2) ** 9 - Fraction(-2) ** 9) / 18
    return int(v) if v.denominator == 1 else float(v)


def check(k=108, top=2):
    import math
    comp = lambda x: k * (2 * x ** 6 - 4 * x ** 3 - 2) ** 8 * (x ** 5 - x * x)
    gp = lambda u: comp(math.copysign(abs(u + 1) ** (1 / 3), u + 1)) / (3 * math.copysign(abs(u + 1) ** (1 / 3), u + 1) ** 2)
    n = 20000
    h = top / n
    s = gp(0.0) + gp(float(top)) + sum((4 if i % 2 else 2) * gp(i * h) for i in range(1, n))
    v = s * h / 3
    return int(round(v)) if abs(v / round(v) - 1) < 1e-8 else v
