"""ข้อ 28 — The constant term of (5x + 7)(3x − 4) is 7·(−4) = −28.

(px + q)(rx + s) has constant term a. ``check`` compares both sides at x = 1."""

PARAMS = {'p': 5, 'q': 7, 'r': 3, 's': -4}
ANSWER = -28
VARIANTS = [{'q': 2}, {'p': 1, 's': 9}, {'q': -3, 'r': 8, 's': -6}]


def solve(p=5, q=7, r=3, s=-4):
    return q * s


def check(p=5, q=7, r=3, s=-4):
    return (p + q) * (r + s) - p * r - (p * s + q * r)
