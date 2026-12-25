"""ข้อ 42 — with t = 2^(x/2): the numerator is (t² − 1)(t² − 4)/t² and the denominator (t − 2)/t², so the limit at t = 2 is
3 · 4 = 12.

In general 4 is k², 5 is k² + 1, the 2 before 2⁻ˣ is k, and x → 2 log₂ k. ``check`` averages the quotient on both sides."""
import math

PARAMS = {'k': 2}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 5}]


def solve(k):
    return (k * k - 1) * 2 * k


def check(k):
    g = lambda x: (2 ** x + k * k * 2 ** -x - k * k - 1) / (2 ** (-x / 2) - k * 2 ** -x)
    c, h = 2 * math.log2(k), 1e-4
    return (g(c + h) + g(c - h)) / 2
