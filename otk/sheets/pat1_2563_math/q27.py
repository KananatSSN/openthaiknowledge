"""ข้อ 27 — choose the 3 digits in C(5, 3) = 10 ways; one of them is used twice: 3 · 4!/2! = 36 numbers. 360 in all.

n digits are available, exactly k are used and the number has ``size`` places. ``solve`` counts arrangements using all k by
inclusion–exclusion; ``check`` lists every number."""
from itertools import product
from math import comb

PARAMS = {'n': 5, 'k': 3, 'size': 4}
ANSWER = 360
VARIANTS = [{'n': 6}, {'k': 2}, {'k': 4, 'size': 5}]


def solve(n, k, size):
    return comb(n, k) * sum((-1) ** i * comb(k, i) * (k - i) ** size for i in range(k + 1))


def check(n, k, size):
    return sum(len(set(digits)) == k for digits in product(range(1, n + 1), repeat=size))
