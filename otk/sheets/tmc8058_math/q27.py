"""ข้อ 27 — With u = −kv, k > 0: k(x² − 4) = x(9 − x), so x is −1 or 3, …, 8: the sum is 32.

``check`` tests the sign of the ratio of the two vectors for each x; c is the 9."""
from fractions import Fraction

PARAMS = {'c': 9}
ANSWER = 32
VARIANTS = [{'c': 5}]


def solve(c=9):
    # 2 < x < c, or −2 < x < 0
    return sum(range(3, c)) - 1


def check(c=9):
    total = 0
    for x in range(-100, 101):
        # (x² − 4)u = (x² − cx)v
        left, right = x * x - 4, x * x - c * x
        if left and Fraction(right, left) < 0:
            total += x
    return total
