"""ข้อ 4 — 720 − 6 · 7 · 8.

``check`` looks at every small cube; h is the 10 cm."""
PARAMS = {'h': 10}
ANSWER = 384
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 8 * 9 * h - 6 * 7 * (h - 2)


def check(h=10):
    return sum(1 for x in range(8) for y in range(9) for z in range(h) if x in (0, 7) or y in (0, 8) or z in (0, h - 1))

