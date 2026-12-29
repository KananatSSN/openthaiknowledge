"""ข้อ 12 — (a − b)² > 0 gives a/b + b/a > 2, the opposite of 1.

``check`` tests numbers and unit vectors."""
from fractions import Fraction as F
from math import cos, sin

PARAMS = {'sign': '<'}                          # the sign in statement 1
ANSWER = '1'
VARIANTS = [{'sign': '>'}]


def solve(sign='<'):
    return '1' if sign == '<' else 'ไม่มี'


def check(sign='<'):
    P = [(F(a, 3), F(b, 3)) for a in range(1, 13) for b in range(1, 13) if a != b]
    one = all((a / b + b / a < 2) == (sign == '<') for a, b in P)
    two = all(a / b ** 2 + b / a ** 2 > 1 / a + 1 / b for a, b in P)
    three = all(cos(s) * cos(t) + sin(s) * sin(t) <= 1 + 1e-12 for s in range(20) for t in range(20))
    Q = [F(p, q) for p in range(-4, 5) for q in (1, 2, 3)]
    four = all(isinstance(a + b, F) and a + 0 == a and a + -a == 0 for a in Q for b in Q)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
