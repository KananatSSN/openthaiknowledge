"""ข้อ 1.34 — every example fits a ♥ b = a(10 + b), so 3 ♥ 2 = 36.

The answer is 3 ♥ 2. ``check`` fits a(k + b) from the first example and confirms the others."""

from fractions import Fraction

PARAMS = {'ex': ((2, 3, 26), (4, 2, 48), (5, 1, 55)), 'q': (3, 2)}
ANSWER = 36
VARIANTS = [{'q': (6, 3)}, {'q': (7, 0)}, {'ex': ((2, 3, 30), (4, 2, 56), (5, 1, 65)), 'q': (3, 2)}]


def solve(ex=((2, 3, 26), (4, 2, 48), (5, 1, 55)), q=(3, 2)):
    k = Fraction(ex[0][2], ex[0][0]) - ex[0][1]
    assert all(a * (k + b) == r for a, b, r in ex)
    v = q[0] * (k + q[1])
    return int(v) if v.denominator == 1 else float(v)


def check(ex=((2, 3, 26), (4, 2, 48), (5, 1, 55)), q=(3, 2)):
    for k in range(0, 100):
        if all(a * k + a * b == r for a, b, r in ex):
            return q[0] * k + q[0] * q[1]
    return None
