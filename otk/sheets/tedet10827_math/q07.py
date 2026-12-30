"""ข้อ 7 — Four sides of 7 cm and two of 24 − 14 = 10 cm.

``check`` adds the triangles and removes the inner sides; p is the 24 cm."""
PARAMS = {'p': 24}
ANSWER = 48
VARIANTS = [{'p': 26}]


def solve(p=24):
    base = p - 2 * 7
    return 4 * 7 + 2 * base


def check(p=24):
    base = next(b for b in range(1, 14) if 7 + 7 + b == p)
    # six inner segments, each used twice: four legs and two bases
    inner = 4 * 7 + 2 * base
    return 6 * p - 2 * inner

