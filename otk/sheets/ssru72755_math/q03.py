"""ข้อ 1.3 — |Z/7Z| = 7 (the cosets 7Z + r, r = 0…6).

The answer is the count. ``check`` collects the cosets of nZ meeting −5n…5n.
"""

PARAMS = {"n": 7}
ANSWER = 7
VARIANTS = [{"n": 2}, {"n": 12}, {"n": 1}]


def solve(n=7):
    return n


def check(n=7):
    window = range(-5 * n, 5 * n + 1)
    return len({frozenset(x for x in window if (x - r) % n == 0) for r in window})
