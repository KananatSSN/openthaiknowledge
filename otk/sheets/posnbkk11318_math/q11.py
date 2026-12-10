"""ข้อ 11 — 3·2⁴ = 48 colourings avoid equal neighbours; a colour used three times must sit on pillars 1, 3, 5, leaving 2·2 choices: 48 − 3·4 = 36.

The answer is the count with k colours (5 pillars, at most 2 per colour). ``check`` tries every colouring."""

PARAMS = {'k': 3}
ANSWER = 36
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 5}]


def solve(k=3):
    return k * (k - 1) ** 4 - k * (k - 1) ** 2


def check(k=3):
    from itertools import product
    return sum(1 for c in product(range(k), repeat=5) if all(c[i] != c[i + 1] for i in range(4)) and max(c.count(x) for x in set(c)) <= 2)
