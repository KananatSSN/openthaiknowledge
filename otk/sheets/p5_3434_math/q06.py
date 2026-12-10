"""ข้อ 6 — 3 2/5 + 0.42/7.5 = 3.4 + 0.056 = 3.456, and 5 − 3.456 = 1.544 (option 4).

The answer is target − (mixed number + p/q). ``solve`` uses fractions, ``check`` 30-digit decimals."""

from fractions import Fraction

PARAMS = {'m': (3, 2, 5), 'p': 0.42, 'q': 7.5, 'target': 5}
ANSWER = 1.544
VARIANTS = [{'target': 6}, {'p': 0.6}, {'m': (2, 1, 4), 'p': 0.81, 'q': 4.5}]
TOL = 1e-12


def solve(m=(3, 2, 5), p=0.42, q=7.5, target=5):
    v = target - (m[0] + Fraction(m[1], m[2]) + Fraction(str(p)) / Fraction(str(q)))
    return int(v) if v.denominator == 1 else float(v)


def check(m=(3, 2, 5), p=0.42, q=7.5, target=5):
    from decimal import Decimal, getcontext
    getcontext().prec = 30
    v = Decimal(target) - (Decimal(m[0]) + Decimal(m[1]) / Decimal(m[2]) + Decimal(str(p)) / Decimal(str(q)))
    return int(v) if v == v.to_integral_value() else float(v)
