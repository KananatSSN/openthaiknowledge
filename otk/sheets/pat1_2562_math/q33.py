"""ข้อ 33 — aₙ = 6n − 1, so each term is 6 − 1/2ᵏ and m = 60 − (1 − 1/2¹⁰) = 59 + 1/1024; the greatest whole number below is 59.

Sₙ = pn² + qn and there are K terms. ``check`` takes a_(2ᵏ) as a difference of the given sums."""
import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': 2, 'K': 10}
ANSWER = 59
VARIANTS = [{'K': 5}, {'p': 2, 'q': 5}, {'p': 5, 'q': 5, 'K': 7}]


def solve(p, q, K):
    m = 2 * p * K + (q - p) * (1 - Fraction(1, 2 ** K))
    return math.ceil(m) - 1


def check(p, q, K):
    S = lambda n: p * n * n + q * n
    m = sum(Fraction(S(2 ** k) - S(2 ** k - 1), 2 ** k) for k in range(1, K + 1))
    n = 0
    while n + 1 < m:
        n += 1
    return n
