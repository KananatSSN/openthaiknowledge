"""ข้อ 29 — 3 spiders, 1 dragonfly and 2 flies.

``check`` tries all numbers; w is the 4 pairs of wings."""
PARAMS = {'w': 4}
ANSWER = 2
VARIANTS = [{'w': 5}]


def solve(w=4):
    spiders = (42 - 6 * 6) // 2
    insects = 6 - spiders
    return 2 * insects - w


def check(w=4):
    found = [f for d in range(7) for f in range(7 - d) if 6 * (d + f) + 8 * (6 - d - f) == 42 and 2 * d + f == w]
    return found[0] if len(found) == 1 else None

