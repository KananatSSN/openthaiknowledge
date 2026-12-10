"""ข้อ 3 — 800 m in 25 minutes, so 1,300 m take (25/800) × 1,300 = 40.625 minutes (option 2). The answer is the value of that expression. ``check`` searches for x with x·800 = 25·1,300, in thousandths."""

from fractions import Fraction

PARAMS = {'q1': 800, 'c1': 25, 'q2': 1300}
ANSWER = 40.625
VARIANTS = [{'q2': 1600}, {'c1': 20}, {'q1': 400, 'c1': 3, 'q2': 1000}]


def solve(q1=800, c1=25, q2=1300):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=800, c1=25, q2=1300):
    for k in range(0, 100000001):
        if k * q1 == c1 * q2 * 1000:
            return k // 1000 if k % 1000 == 0 else k / 1000
    return None
