"""ข้อ 30 — F = 1.8C + 32 with F = C gives −40. The answer is the option number.

``check`` tests the options on the line; o lists the options."""
from fractions import Fraction

PARAMS = {'o': (-250, -40, 60, 130, 450)}
ANSWER = 2
VARIANTS = [{'o': (-250, 60, 130, -40, 450)}]


def solve(o=(-250, -40, 60, 130, 450)):
    return o.index(Fraction(-3200, 212 - 132)) + 1


def check(o=(-250, -40, 60, 130, 450)):
    ok = [k for k, t in enumerate(o, 1) if (t - 32) * 100 == (212 - 32) * t]
    return ok[0] if len(ok) == 1 else None
