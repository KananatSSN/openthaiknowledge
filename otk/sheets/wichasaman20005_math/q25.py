"""ข้อ 25 — a₂₁₋ⱼ − aⱼ = (21 − 2j)d, so the terms are 1/((2j + 1)(2j + 3)d) for j = 0 … 9. That telescopes to
(1/d)·½(1 − 1/21) = (21/2)(10/21) = 5.

N terms (even) with common difference d. ``check`` builds a concrete sequence and adds the N/2 terms."""
from fractions import Fraction

PARAMS = {'N': 20, 'd': Fraction(2, 21)}
ANSWER = 5
VARIANTS = [{'N': 10, 'd': Fraction(2)}, {'N': 30, 'd': Fraction(3, 31)}, {'N': 8, 'd': Fraction(1, 3)}]


def solve(N=20, d=Fraction(2, 21)):
    m = N // 2
    return Fraction(m) / ((2 * m + 1) * d)


def check(N=20, d=Fraction(2, 21)):
    a = [Fraction(7) + k * d for k in range(N)]       # a[0] is a₁
    total = Fraction(0)
    for j in range(N // 2):
        hi, lo = a[N - 1 - j], a[j]                   # a_{N−j} − a_{1+j}
        total += 1 / ((N + 1 - 2 * j) * (hi - lo))
    return total
