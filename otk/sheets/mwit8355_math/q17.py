"""ข้อ 17 — cards 1-60 face up; flip the multiples of 2, then of 3: a card is up if flipped 0 or 2 times, i.e. coprime to 6 (20) or a multiple
of 6 (10): 30.

The answer is the count face up. ``solve`` uses inclusion-exclusion; ``check`` flips the cards.
"""

PARAMS = {"n": 60, "steps": (2, 3)}
ANSWER = 30
VARIANTS = [{"n": 100}, {"steps": (2, 5)}, {"n": 61, "steps": (3, 4)}]


def solve(n=60, steps=(2, 3)):
    p, q = steps
    from math import lcm
    both = n // lcm(p, q)
    only = n // p + n // q - 2 * both
    return n - only


def check(n=60, steps=(2, 3)):
    up = [True] * (n + 1)
    for s in steps:
        for k in range(s, n + 1, s):
            up[k] = not up[k]
    return sum(up[1:])
