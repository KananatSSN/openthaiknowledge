"""ข้อ 2 — |c − x| = c + |x| ⇔ |x| + x = 0 (c = 1): both say x ≤ 0 (for x > 0, |c − x| < c + x; for c = 0 the left side always holds).

A proof item; the answer records the grid points of −3…3 (step 1/4) where the two statements disagree (none). ``solve`` uses the
characterisation; ``check`` tests both statements directly.
"""

from fractions import Fraction

PARAMS = {"c": 1}
ANSWER = ()
VARIANTS = [{"c": 2}, {"c": Fraction(1, 2)}, {"c": 0}]
NOTE = "A proof; recorded as the points where the two sides of the equivalence disagree (none)."

GRID = [Fraction(i, 4) for i in range(-12, 13)]


def solve(c=1):
    return () if c > 0 else tuple(float(x) for x in GRID if x > 0)


def check(c=1):
    return tuple(float(x) for x in GRID if (abs(c - x) == c + abs(x)) != (abs(x) + x == 0))
