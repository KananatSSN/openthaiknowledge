"""ข้อ 2.4 — 4A + 3 = 11 gives A = 2, so the base is 4: 2301₄ = 128 + 48 + 0 + 1 = 177.

The answer is the value. ``check`` reads the digits with repeated multiplication."""

from fractions import Fraction

PARAMS = {'digits': (2, 3, 0, 1), 'k': 4, 'c': 3, 'rhs': 11}
ANSWER = 177
VARIANTS = [{'rhs': 15}, {'digits': (1, 2, 3, 0)}, {'k': 2, 'rhs': 9}]
NOTE = 'Variants keep every digit below the base.'


def solve(digits=(2, 3, 0, 1), k=4, c=3, rhs=11):
    A = Fraction(rhs - c, k)
    base = A + 2
    v = sum(dg * base ** (len(digits) - 1 - i) for i, dg in enumerate(digits))
    return int(v) if v.denominator == 1 else float(v)


def check(digits=(2, 3, 0, 1), k=4, c=3, rhs=11):
    A = next(a for a in range(0, 100) if k * a + c == rhs)
    v = 0
    for dg in digits:
        v = v * (A + 2) + dg
    return v
