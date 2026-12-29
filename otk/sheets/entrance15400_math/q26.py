"""ข้อ 26 — a^(m − n) = aᵖ gives m − n = p, for a other than 1. In 3 the exponents are equal, and in 4 aⁿ = aᵐ.

``check`` tests small whole exponents with a ≠ 1."""
from fractions import Fraction as F

PARAMS = {'s': -1}                              # aᵐ/a⁻ⁿ = a^(m + sn) in statement 1
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else '1, 2'


def check(s=-1):
    A, N = (F(1, 2), F(2), F(3)), range(1, 7)
    t = (all(a ** m / a ** -n == a ** (m + s * n) for a in A for m in N for n in N),
         all(m - n - p == 0 for a in A for m in N for n in N for p in N if a ** m / a ** n == a ** p),
         all(m * n == 1 for a in A for m in N for n in N if a ** m == a ** n),
         all(a ** m * a ** n == 1 for a in A for m in N for n in N if a ** m == a ** n))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
