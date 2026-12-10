"""ข้อ 17 — 3 litres go 39 km, so 702 km need 54 litres (option 2).

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 39, 'c1': 3, 'q2': 702}
ANSWER = 54
VARIANTS = [{'q2': 520}, {'q1': 36}, {'q1': 45, 'c1': 4, 'q2': 675}]


def solve(q1=39, c1=3, q2=702):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=39, c1=3, q2=702):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
