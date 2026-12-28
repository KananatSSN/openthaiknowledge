"""ข้อ 24 — The x terms are −6x + 20x = 14x.

(px + q)(rx + s) has x-coefficient k. ``check`` compares the product at x = 1 and x = −1."""

PARAMS = {'p': 3, 'q': 5, 'r': 4, 's': -2}
ANSWER = 14
VARIANTS = [{'q': 2}, {'r': 7}, {'p': 1, 's': 9}]


def solve(p=3, q=5, r=4, s=-2):
    return p * s + q * r


def check(p=3, q=5, r=4, s=-2):
    return ((p + q) * (r + s) - (q - p) * (s - r)) // 2
