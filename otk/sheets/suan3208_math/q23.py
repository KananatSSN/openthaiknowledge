"""ข้อ 23 — four-digit numbers from cards 0–5, each used once: 5 × 5 × 4 × 3 = 300.

The answer is the count. ``check`` lists the permutations."""

PARAMS = {'cards': 6, 'digits': 4}
ANSWER = 300
VARIANTS = [{'cards': 5}, {'digits': 3}, {'cards': 10, 'digits': 2}]


def solve(cards=6, digits=4):
    import math
    return (cards - 1) * math.perm(cards - 1, digits - 1)


def check(cards=6, digits=4):
    from itertools import permutations
    return sum(1 for p in permutations(range(cards), digits) if p[0] != 0)
