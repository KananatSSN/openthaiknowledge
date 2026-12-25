"""ข้อ 20 — b = f(0) = 2 and 1 + a + b = 1 − b gives a = −4, so f(½) = ⅛ − 2 + 2 = 0.125, as the key says. It is not among the choices.

``t`` is the ½ and ``c`` the 1 of (x − 1)² + 1. ``check`` tries whole a and b."""
from fractions import Fraction

PARAMS = {'t': Fraction(1, 2), 'c': 1}
ANSWER = Fraction(1, 8)
VARIANTS = [{'t': Fraction(1, 4)}, {'t': 1}, {'t': Fraction(1, 3), 'c': 4}]


def solve(t, c):
    b = 1 + c
    return t ** 3 - 2 * b * t + b


def check(t, c):
    out = []
    for a in range(-30, 31):
        for b in range(-30, 31):
            mid = lambda x: x ** 3 + a * x + b
            if mid(0) == (0 - 1) ** 2 + c and mid(1) == 1 - b:
                out.append(mid(t))
    return out[0] if len(out) == 1 else None
