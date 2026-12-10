"""ข้อ 38 — 6 colours for the base, proper colourings of the 4-cycle of sides with the other 5: 6·(4⁴ + 4) = 1560 in place. Up to the
pyramid's rotations (Burnside): (1560 + 0 + 6·5·4 + 0)/4 = 420.

The answer is the count up to rotation. ``solve`` uses Burnside's lemma; ``check`` lists every colouring and keeps one per orbit."""

PARAMS = {'k': 6}
ANSWER = 420
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 5}]


def solve(k=6):
    m = k - 1
    fixed_id = k * ((m - 1) ** 4 + (m - 1))
    fixed_half = k * m * (m - 1)
    return (fixed_id + fixed_half) // 4


def check(k=6):
    from itertools import product
    seen = set()
    for base, *s in product(range(k), repeat=5):
        if base in s or any(s[i] == s[(i + 1) % 4] for i in range(4)):
            continue
        seen.add(min((base,) + tuple(s[(i + r) % 4] for i in range(4)) for r in range(4)))
    return len(seen)
