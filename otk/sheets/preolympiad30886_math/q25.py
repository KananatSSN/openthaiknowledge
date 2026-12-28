"""ข้อ 25 — r = p/q in lowest terms needs p and q to divide 15; the coprime pairs number 9.

15 is ``n``. ``check`` tries r = k/n for whole k (15r is an integer)."""
import math
from fractions import Fraction

PARAMS = {'n': 15}
ANSWER = 9
VARIANTS = [{'n': 6}, {'n': 12}, {'n': 7}]


def solve(n=15):
    divisors = [d for d in range(1, n + 1) if n % d == 0]
    return sum(math.gcd(p, q) == 1 for p in divisors for q in divisors)


def check(n=15):
    return sum((n / Fraction(k, n)).denominator == 1 for k in range(1, n * n + 1))
