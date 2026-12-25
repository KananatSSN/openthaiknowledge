"""ข้อ 4 — with t = 2ˣ: (t − 4)(t − √2) > 0, so R − A is ½ ≤ x ≤ 2, which holds the whole numbers 1 and 2.

The inequality is 2²ˣ − 2ˣ⁺ᵖ > 2ˣ⁺ᑫ − 2ᵖ⁺ᑫ. ``check`` tests whole numbers in the printed form."""
from math import ceil, floor

PARAMS = {'p': 2, 'q': 0.5}
ANSWER = 2
VARIANTS = [{'p': 5}, {'p': 3, 'q': -1.5}, {'p': 0.5, 'q': 0.25}]


def solve(p, q):
    return floor(max(p, q)) - ceil(min(p, q)) + 1


def check(p, q):
    gap = lambda x: 2 ** (2 * x) - 2 ** (x + p) - 2 ** (x + q) + 2 ** (p + q)
    return sum(not gap(x) > 1e-9 for x in range(-20, 21))
