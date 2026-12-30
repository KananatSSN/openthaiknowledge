"""ข้อ 2 — g(n) = log₃(n + 1), so k = 27 − 1 = 26 with digit sum 8.

``check`` multiplies the arguments of the logarithms exactly; b is the base."""
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = 8
VARIANTS = [{'b': 7}]


def solve(b=3):
    p = b
    while p - 1 < 10:
        p *= b
    return sum(divmod(p - 1, 10))


def check(b=3):
    product = Fraction(1)
    for n in range(1, 100):
        product *= 1 + Fraction(1, n)
        p = b
        while p < product:
            p *= b
        if n >= 10 and p == product:
            return sum(int(d) for d in str(n))
    raise ValueError('no k')
