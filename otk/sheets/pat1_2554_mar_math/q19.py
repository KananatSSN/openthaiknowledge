"""ข้อ 19 — f = ax³/6 + bx²/2 + cx + 2 with f′(1) = 0 and f(1) = −5: subtracting, a/3 + b/2 = 7, so 2a + 3b = 42.

−5 is ``low``. ``check`` builds f for several a."""
from fractions import Fraction

PARAMS = {'low': -5}
ANSWER = 42
VARIANTS = [{'low': 0}, {'low': -1}, {'low': 1}]


def solve(low):
    return 6 * (2 - low)


def check(low):
    out = set()
    for a in range(-3, 4):
        b = next(Fraction(k, 3) for k in range(-400, 400)
                 if Fraction(a, 6) + Fraction(k, 6) - (Fraction(a, 2) + Fraction(k, 3)) + 2 == low)
        out.add(2 * a + 3 * b)
    return out.pop() if len(out) == 1 else None
