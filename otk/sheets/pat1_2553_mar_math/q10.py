"""ข้อ 10 — y = log₂ b and 2x = yᵃ, so x = ½(log₂ b)ᵃ: choice 1.

The 2 in log_y 2x is ``k``. The answer lists the choices that agree. ``check`` starts from x and y."""
import math

PARAMS = {'k': 2}
ANSWER = (1,)
VARIANTS = [{'k': 0.5}, {'k': 1}, {'k': 4}]


def solve(k):
    return tuple(i for i, c in enumerate((0.5, 2), 1) if c == 1 / k)


def check(k):
    good = [True] * 4
    for x, y in ((3, 2.5), (0.7, 4), (5, 0.3)):
        a, L = math.log(k * x) / math.log(y), math.log2(2 ** y)
        values = (L ** a / 2, 2 * L ** a, a * L / 2, 2 * a * L)
        good = [g and abs(v - x) < 1e-9 for g, v in zip(good, values)]
    return tuple(i for i, g in enumerate(good, 1) if g)
