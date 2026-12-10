"""ข้อ 22 — a₁₁ = S₁₁ − S₁₀ = 22 and S₁₁ = 11a₆ gives a₆ = 7, so d = 3, a₁ = −8 and S₉ = 9(−8 + 16)/2 = 36.

The answer is S_k from S_n and S_{n+1}. ``check`` solves for a and d by elimination and adds the terms."""

from fractions import Fraction

PARAMS = {'n': 10, 'Sn': 55, 'Sn1': 77, 'k': 9}
ANSWER = 36
VARIANTS = [{'k': 20}, {'Sn1': 70}, {'n': 5, 'Sn': 20, 'Sn1': 30, 'k': 3}]


def solve(n=10, Sn=55, Sn1=77, k=9):
    last = Sn1 - Sn                                   # a_{n+1}
    mid = Fraction(Sn1, n + 1)                        # a at position (n + 2)/2
    d = (last - mid) / (n + 1 - Fraction(n + 2, 2))
    a = last - n * d
    return k * (2 * a + (k - 1) * d) / 2


def check(n=10, Sn=55, Sn1=77, k=9):
    # n·a + n(n−1)/2·d = Sn ; (n+1)·a + (n+1)n/2·d = Sn1
    m = [[Fraction(n), Fraction(n * (n - 1), 2), Fraction(Sn)],
         [Fraction(n + 1), Fraction((n + 1) * n, 2), Fraction(Sn1)]]
    f = m[1][0] / m[0][0]
    m[1] = [x - f * y for x, y in zip(m[1], m[0])]
    d = m[1][2] / m[1][1]
    a = (m[0][2] - m[0][1] * d) / m[0][0]
    return sum(a + i * d for i in range(k))
