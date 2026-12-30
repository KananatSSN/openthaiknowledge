"""ข้อ 87 — C(10, 3) · 2⁷/3¹⁰ = 15 · 2¹⁰/3¹⁰.

``check`` builds the distribution pupil by pupil; the answer is the number in front of (2/3)¹⁰ and k is the number of pencils."""
from fractions import Fraction
from math import comb

PARAMS = {'k': 3}
ANSWER = 15
VARIANTS = [{'k': 2}]


def solve(k=3):
    return comb(10, k) / 2 ** k


def check(k=3):
    dist = {0: Fraction(1)}
    for _ in range(10):
        new = {}
        for n, p in dist.items():
            new[n + 1] = new.get(n + 1, 0) + p / 3
            new[n] = new.get(n, 0) + p * 2 / 3
        dist = new
    return float(dist[k] / Fraction(2, 3) ** 10)
