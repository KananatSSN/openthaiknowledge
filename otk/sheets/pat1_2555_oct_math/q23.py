"""ข้อ 23 — x̄ = 3, ȳ = 6, m = 17/10 = 1.7 and c = 0.9: m + c = 2.6 and at 15, 26.4. Both are true.

``ys`` go with x = 1, …, 5; ``claims`` are the 2.6 and 26.4. ``check`` lowers the sum of squares by small steps."""
from fractions import Fraction

PARAMS = {'ys': (3, 4, 6, 7, 10), 'claims': (Fraction(13, 5), Fraction(132, 5))}
ANSWER = (True, True)
VARIANTS = [{'ys': (3, 4, 6, 7, 11)}, {'ys': (1, 2, 3, 4, 5), 'claims': (1, 14)}, {'claims': (Fraction(13, 5), 26)}]


def solve(ys, claims):
    m = Fraction(sum((x - 3) * y for x, y in enumerate(ys, 1)), 10)
    c = Fraction(sum(ys), 5) - 3 * m
    return m + c == claims[0], 15 * m + c == claims[1]


def check(ys, claims):
    m = c = 0.0
    for _ in range(4000):
        err = [m * x + c - y for x, y in enumerate(ys, 1)]
        m -= 0.015 * sum(e * x for x, e in enumerate(err, 1))
        c -= 0.015 * sum(err)
    return abs(m + c - claims[0]) < 1e-6, abs(15 * m + c - claims[1]) < 1e-6
