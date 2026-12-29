"""ข้อ 23 — 3 − 4 + 5 − 6 = −2.

|p| + q + |r| − |s|. ``check`` uses |x| = √(x²)."""

PARAMS = {'p': -3, 'q': -4, 'r': -5, 's': -6}
ANSWER = -2
VARIANTS = [{'q': 4}, {'p': 8, 's': -1}, {'r': -20, 'q': -9}]


def solve(p=-3, q=-4, r=-5, s=-6):
    return abs(p) + q + abs(r) - abs(s)


def check(p=-3, q=-4, r=-5, s=-6):
    return (p * p) ** 0.5 + q + (r * r) ** 0.5 - (s * s) ** 0.5
