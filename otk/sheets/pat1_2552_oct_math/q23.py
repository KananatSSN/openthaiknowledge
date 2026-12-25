"""ข้อ 23 — Iₙ = ((n − 1)/n, 1), so 1/n ≤ 3/2554 and the least n is 852, as the key says. It is not among the choices.

2552/2554 as the left end would give 1277, choice 3, so 2551 is probably a misprint. ``p`` and ``q`` are the 2551 and 2554. ``check`` builds the
intersections one by one."""
from fractions import Fraction

PARAMS = {'p': 2551, 'q': 2554}
ANSWER = 852
VARIANTS = [{'p': 2552}, {'p': 2550}, {'p': 7, 'q': 9}]


def solve(p, q):
    return -(-q // (q - p))


def check(p, q):
    left, right, n = Fraction(0), Fraction(1), 1
    while left < Fraction(p, q) or right > Fraction(2553, 2552):
        n += 1
        left, right = max(left, Fraction(n - 1, n)), min(right, Fraction(n))
    return n
