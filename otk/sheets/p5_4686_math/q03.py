"""ข้อ 3 — a dozen and a half (18) notebooks cost 342 baht, so 760 baht buys 18/342 × 760 = 40 (option 4). The answer is the value of that expression.

The answer is the amount for q2 at the same rate. ``check`` searches for x with x·q1 = c1·q2."""

from fractions import Fraction

PARAMS = {'q1': 342, 'c1': 18, 'q2': 760}
ANSWER = 40
VARIANTS = [{'q2': 950}, {'q1': 228, 'q2': 380}, {'q1': 150, 'c1': 12, 'q2': 500}]


def solve(q1=342, c1=18, q2=760):
    v = Fraction(c1, q1) * q2
    return int(v) if v.denominator == 1 else float(v)


def check(q1=342, c1=18, q2=760):
    for k in range(0, 10000001):
        if k * q1 == c1 * q2 * 100:
            return k / 100 if k % 100 else k // 100
    return None
