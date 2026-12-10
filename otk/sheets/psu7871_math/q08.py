"""ข้อ 8 — each of 5 tests errs independently with probability 0.001: exactly two err with C(5, 2)(0.001)²(0.999)³ (option 3).

The answer is the probability. ``check`` adds the probabilities of every set of wrong results."""

PARAMS = {'n': 5, 'k': 2, 'err': 0.001}
ANSWER = 10 * 0.001 ** 2 * 0.999 ** 3
VARIANTS = [{'k': 1}, {'err': 0.01}, {'n': 6}]
TOL = 1e-15


def solve(n=5, k=2, err=0.001):
    from math import comb
    return comb(n, k) * err ** k * (1 - err) ** (n - k)


def check(n=5, k=2, err=0.001):
    from itertools import product
    return sum(err ** sum(s) * (1 - err) ** (n - sum(s)) for s in product((0, 1), repeat=n) if sum(s) == k)
