"""ข้อ 45 — log₂ x = 1 or −3 gives A = {2, 1/8}, and 2ˣ = 2 or 4 gives B = {1, 2}: ⅛ · 1 · 2.

The printed key says 0.125, the product without the 2. ``check`` tries exponents and eighths."""
from math import log

PARAMS = {'k': 3}                               # (log₂ x)² + 8 log₁₆ x − k = 0
ANSWER = 0.25
VARIANTS = [{'k': 8}, {'k': 15}]


def solve(k=3):
    r = (1 + k) ** 0.5
    A, B = {2 ** (-1 + r), 2 ** (-1 - r)}, {1.0, 2.0}
    p = 1
    for x in A | B:
        p *= x
    return p


def check(k=3):
    xs = {2.0 ** (e / 2) for e in range(-20, 21)} | {n / 8 for n in range(1, 80)}
    both = {x for x in xs if abs(log(x, 2) ** 2 + 8 * log(x, 16) - k) < 1e-9 or (x < 20 and abs(2 ** (2 * x + 1) - 12 * 2 ** x + 16) < 1e-9)}
    p = 1
    for x in both:
        p *= x
    return p
