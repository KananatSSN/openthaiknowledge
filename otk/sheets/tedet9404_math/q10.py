"""ข้อ 10 — 9 cm on the map. The answer is the option number.

``check`` scales the options down; o is in metres."""
from fractions import Fraction

PARAMS = {'o': [450, 900, 4500, 9000, 45000]}
ANSWER = 3
VARIANTS = [{'o': [900, 4500, 9000, 45000, 450]}]


def solve(o=[450, 900, 4500, 9000, 45000]):
    return o.index((2 + 7) * 50000 // 100) + 1


def check(o=[450, 900, 4500, 9000, 45000]):
    return next(k for k, m in enumerate(o, 1) if Fraction(m * 100, 50000) == 2 + 7)

