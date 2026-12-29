"""ข้อ 17 — D_f = (−b/a, ∞); h also needs 1/(x − c) > 0, x > c.

``check`` tests eighths of whole numbers."""
from fractions import Fraction as F

PARAMS = {'a': 2, 'b': 1, 'c': 1}
ANSWER = '(-1/2, 1]'
VARIANTS = [{'c': 3}, {'a': 4, 'b': 3}]


def solve(a=2, b=1, c=1):
    return f'({F(-b, a)}, {c}]'


def check(a=2, b=1, c=1):
    xs = [F(i, 8) for i in range(-80, 81)]
    out = [x for x in xs if a * x + b > 0 and not (x != c and F(1) / (x - c) > 0)]
    return f'({out[0] - F(1, 8)}, {out[-1]}]'
