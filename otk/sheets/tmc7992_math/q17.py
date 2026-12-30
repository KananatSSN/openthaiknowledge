"""ข้อ 17 — The three products are 0 when added, so |t + m + c|² = 1 + 16 + 64 = 81.

``check`` solves for the products and adds the parts of vectors at right angles; L is |c|."""
from math import hypot

PARAMS = {'L': 8}
ANSWER = 9
VARIANTS = [{'L': 4 * 2 ** 0.5}]


def solve(L=8):
    return (17 + L * L) ** 0.5


def check(L=8):
    # tm + tc = 0, mc + mt = 0, ct + cm = 0 force every product to be 0
    solutions = [(p, q, r) for p in range(-3, 4) for q in range(-3, 4) for r in range(-3, 4) if p + q == q + r == p + r == 0]
    assert solutions == [(0, 0, 0)]
    return hypot(1, 4, L)
