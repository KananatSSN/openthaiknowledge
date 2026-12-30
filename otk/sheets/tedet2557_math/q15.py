"""ข้อ 15 — The outline has 4 quarter circles of radius 6: 2 · 36π + 12π · 30.

``check`` compares the surface for two values of π; h is the height 10 of a roll."""
PARAMS = {'h': 10}
ANSWER = 432
VARIANTS = [{'h': 12}]


def solve(h=10):
    return 2 * 36 + 12 * 3 * h


def check(h=10):
    def surface(p):
        straight = 2 * (2 * 12 + 1 * 12)             # around the six rolls
        base = 24 * 12 + straight * 6 + p * 36
        return 2 * base + (straight + 12 * p) * 3 * h
    return round((surface(4) - surface(3)), 9)

