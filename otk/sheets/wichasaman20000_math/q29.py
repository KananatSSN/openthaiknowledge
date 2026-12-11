"""ข้อ 29 — a 5-digit number of 0s and 1s starts with 1: 2⁴ = 16 of them, and "greater than 10,000" drops 10000 itself: 15.

The answer is how many L-digit 0/1 numbers exceed 10^(L−1). ``check`` lists them."""

from itertools import product

PARAMS = {'L': 5}
ANSWER = 15
VARIANTS = [{'L': 2}, {'L': 7}, {'L': 1}]


def solve(L=5):
    return 2 ** (L - 1) - 1


def check(L=5):
    return sum(1 for t in product('01', repeat=L) if t[0] == '1' and int(''.join(t)) > 10 ** (L - 1))
