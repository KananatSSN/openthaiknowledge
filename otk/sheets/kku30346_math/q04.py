"""ข้อ 4 — for positive a, b, c none of a + b + c ≤ abc, 1/a + 1/b + 1/c ≤ a + b + c, a + b + c ≤ a² + b² + c² always holds (a = b = c =
1/2 breaks all three): option 1.

The answer is the option (the number of always-true statements, plus one). ``low`` is the variables' lower bound (0 means positive).
``solve`` tries points on the diagonal and at the corners; ``check`` searches a 3-D grid.
"""

from fractions import Fraction

PARAMS = {"low": 0}
ANSWER = 1
VARIANTS = [{"low": 1}, {"low": 2}, {"low": Fraction(1, 2)}]

_S = (lambda a, b, c: a + b + c <= a * b * c, lambda a, b, c: 1 / a + 1 / b + 1 / c <= a + b + c,
      lambda a, b, c: a + b + c <= a * a + b * b + c * c)


def _start(low):
    return Fraction(1, 10) if low == 0 else Fraction(low)


def solve(low=0):
    s = _start(low)
    pts = [(t, t, t) for t in (s, s + Fraction(1, 2), s + 1, s + 3)] + [(s, s, s + 20), (s, s + 20, s + 20)]
    return 1 + sum(all(f(*p) for p in pts) for f in _S)


def check(low=0):
    s = _start(low)
    vals = [s + Fraction(k, 3) for k in range(0, 13)] + [s + 10, s + 40]
    pts = [(a, b, c) for a in vals for b in vals for c in vals]
    return 1 + sum(all(f(*p) for p in pts) for f in _S)
