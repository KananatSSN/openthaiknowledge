"""ข้อ 22 — The area r(36 − 2r)/2 is largest for r = 9.

``check`` scans the tenths; p is the 36."""
PARAMS = {'p': 36}
ANSWER = 9
VARIANTS = [{'p': 30}]


def solve(p=36):
    return p / 4


def check(p=36):
    return max(range(1, 5 * p), key=lambda r: r * (10 * p - 2 * r)) / 10

