"""ข้อ 5 — a ⊕ b = a + c·b/a (c = 1) on positive integers: (i) commutative? no (1 ⊕ 2 = 3, 2 ⊕ 1 = 2.5); (ii) some a ⊕ b = 0? no (it is
positive); (iii) some a ⊕ b ≠ 1? yes (1 ⊕ 1 = 2). Option (4).

The answer is the truth of (i), (ii), (iii). ``solve`` uses one witness pair and the sign of c; ``check`` searches a, b ≤ 30.
"""

from fractions import Fraction

PARAMS = {"c": 1}
ANSWER = (False, False, True)
VARIANTS = [{"c": 0}, {"c": -1}, {"c": 2}]


def _op(a, b, c):
    return a + Fraction(c * b, a)


def solve(c=1):
    return (_op(1, 2, c) == _op(2, 1, c) and _op(1, 3, c) == _op(3, 1, c), c < 0, _op(1, 1, c) != 1 or _op(2, 1, c) != 1)


def check(c=1):
    R = range(1, 31)
    return (all(_op(a, b, c) == _op(b, a, c) for a in R for b in R),
            any(_op(a, b, c) == 0 for a in R for b in R),
            any(_op(a, b, c) != 1 for a in R for b in R))
