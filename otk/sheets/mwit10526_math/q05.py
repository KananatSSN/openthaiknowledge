"""ข้อ 5 — a ⊕ b = a + b/a on positive integers: (i) commutative? no (1 ⊕ 2 = 3, 2 ⊕ 1 = 2.5); (ii) some a ⊕ b = 0? no; (iii) some a ⊕ b = 1?
no, since a ⊕ b ≥ 1 + b/a > 1. None is true (this copy prints (iii) with "= 1"; the 8352 recollection has "≠ 1").

The answer is the truth of (i), (ii), (iii). ``solve`` uses a witness and the bound a + b/a > a ≥ 1; ``check`` searches a, b ≤ 30.
"""

from fractions import Fraction

PARAMS = {"t": 1}
ANSWER = (False, False, False)
VARIANTS = [{"t": 3}, {"t": 0}, {"t": 2}]


def _op(a, b):
    return a + Fraction(b, a)


def solve(t=1):
    # a + b/a = t with b = a(t − a) > 0 needs 1 ≤ a < t
    commutes = _op(1, 2) == _op(2, 1)
    return (commutes, False, any(a * (t - a) > 0 for a in range(1, max(t, 1))))      # a + b/a > 0 always


def check(t=1):
    R = range(1, 31)
    return (all(_op(a, b) == _op(b, a) for a in R for b in R),
            any(_op(a, b) == 0 for a in R for b in R),
            any(_op(a, b) == t for a in R for b in R))
