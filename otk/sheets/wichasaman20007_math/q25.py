"""ข้อ 25 — the odd numbers add to n² and the even ones to n(n + 1), so aₙ − bₙ = 1/n − 1/(n + 1): the series
telescopes to 1 (choice 3).

bₙ's evens start at 2r: 2r + … + 2(r + n − 1) = n(n + 2r − 1), so the sum is 1 + 1/2 + … + 1/(2r − 1). ``check`` adds
two million terms in floating point."""
from fractions import Fraction

PARAMS = {'r': 1}
ANSWER = 1
TOL = 1e-5
VARIANTS = [{'r': 2}, {'r': 3}, {'r': 4}]


def solve(r=1):
    return sum(Fraction(1, k) for k in range(1, 2 * r))


def check(r=1):
    total = 0.0
    for n in range(1, 2_000_001):
        total += n / (n * n) - n / (n * (n + 2 * r - 1))
    return total
