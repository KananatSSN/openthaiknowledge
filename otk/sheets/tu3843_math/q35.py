"""ข้อ 35 — 10,000 more sales pay 1,500 more: 15% commission and an 18,000 allowance; ก (19,000) fails, ข holds, ค (25,200, not 25,000)
fails: one true statement.

The answer is the count. ``check`` solves with numpy."""

from fractions import Fraction

PARAMS = {'a': (25500, 50000), 'b': (24000, 40000), 'claims': (19000, 15, (25000, 48000))}
ANSWER = 1
VARIANTS = [{'claims': (18000, 15, (25000, 48000))}, {'claims': (18000, 15, (25200, 48000))}, {'claims': (19000, 10, (25000, 48000))}]


def solve(a=(25500, 50000), b=(24000, 40000), claims=(19000, 15, (25000, 48000))):
    rate = Fraction(a[0] - b[0], a[1] - b[1])
    base = a[0] - rate * a[1]
    g = [base == claims[0], rate * 100 == claims[1], base + rate * claims[2][1] == claims[2][0]]
    return sum(g)


def check(a=(25500, 50000), b=(24000, 40000), claims=(19000, 15, (25000, 48000))):
    import numpy as np
    base, rate = np.linalg.solve(np.array([[1.0, a[1]], [1.0, b[1]]]), np.array([a[0], b[0]], float))
    g = [abs(base - claims[0]) < 1e-6, abs(rate * 100 - claims[1]) < 1e-6, abs(base + rate * claims[2][1] - claims[2][0]) < 1e-6]
    return sum(g)
