"""ข้อ 23 — B ∩ C = {0}, so r = f(0) = −½ and the sum is 1/(1 + ½) = 2/3.

``c`` is the 0.5. ``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'c': Fraction(1, 2)}
ANSWER = Fraction(2, 3)
VARIANTS = [{'c': Fraction(1, 4)}, {'c': Fraction(-1, 3)}, {'c': Fraction(9, 10)}]


def solve(c):
    return 1 / (1 + c)


def check(c):
    B, C = [Fraction(-k, 4) for k in range(21)], [Fraction(k, 4) for k in range(21)]
    image = lambda S: {x * x - c for x in S}
    r = image(B) & image(C) & image(set(B) & set(C))
    assert len(r) == 1
    r, total, term = float(r.pop()), 0, 1
    for _ in range(2000):
        total += term
        term *= r
    return total
