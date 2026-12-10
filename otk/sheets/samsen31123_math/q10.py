"""ข้อ 10 — a metre takes 12·16/32 = 6 worker-days, so 10 m with 24 workers takes 60/24 = 2.5 days.

The answer is the days. ``check`` tries quarter days."""

from fractions import Fraction

PARAMS = {'w1': 12, 'm1': 32, 'd1': 16, 'w2': 24, 'm2': 10}
ANSWER = 2.5
VARIANTS = [{'m2': 20}, {'w2': 16}, {'d1': 20}]


def solve(w1=12, m1=32, d1=16, w2=24, m2=10):
    return float(Fraction(w1 * d1 * m2, m1 * w2))


def check(w1=12, m1=32, d1=16, w2=24, m2=10):
    rate = Fraction(m1, w1 * d1)
    for k in range(1, 10 ** 5):
        d = Fraction(k, 1000)
        if w2 * d * rate >= m2:
            return float(d)
    return None
