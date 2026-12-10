"""ข้อ I.2 — red slips must be at least 70% of those drawn: after 20 + 5k people there are 18 + 3k red, and 18 + 3k ≥ 0.7(20 + 5k) gives
k ≤ 8, so at most 18 + 24 = 42 red slips (60 people, exactly 70%).

The answer is the largest number of red slips. ``solve`` solves the inequality; ``check`` steps through the blocks.
"""

from fractions import Fraction

PARAMS = {"first": (20, 18), "block": (5, 3), "pct": 70}
ANSWER = 42
VARIANTS = [{"pct": 65}, {"first": (10, 9)}, {"block": (4, 2), "pct": 60}]
NOTE = "The box's role in the recollected wording is unclear; read as the transcriber did (red slips at least 70% of those drawn)."


def solve(first=(20, 18), block=(5, 3), pct=70):
    p = Fraction(pct, 100)
    n0, r0 = first
    n, r = block
    k = int((r0 - p * n0) / (p * n - r))
    return r0 + r * k


def check(first=(20, 18), block=(5, 3), pct=70):
    best, k = None, 0
    while k < 10 ** 4:
        people, red = first[0] + block[0] * k, first[1] + block[1] * k
        if 100 * red >= pct * people:
            best = red
        k += 1
    return best
