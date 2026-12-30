"""ข้อ 19 — The difference of numerator and denominator is −32x(x² + 27/2), so x < 0 with a positive denominator: x < −6, x = −4, x = −1;
that is 2559 of the 5127 numbers, and 2568 are left.

``check`` tests every number exactly (the zeros of the denominator are not in A); N is 2563."""
from fractions import Fraction

PARAMS = {'N': 2563}
ANSWER = 2568
VARIANTS = [{'N': 100}]


def solve(N=2563):
    return 2 * N + 1 - (N - 6 + 2)


def check(N=2563):
    count = 0
    for x in range(-N, N + 1):
        low = (x + 2) * (x + 5) * (x + 6) * (x + 3)
        count += low == 0 or not Fraction((x - 2) * (x - 5) * (x - 6) * (x - 3), low) > 1
    return count
