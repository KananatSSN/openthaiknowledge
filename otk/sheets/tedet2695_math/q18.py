"""ข้อ 18 — The outer dice stand on 4 and 5, so the middle one on 5.

``check`` tries the hidden number; s is the sum of the bottom faces."""
PARAMS = {'s': 14}
ANSWER = 2
VARIANTS = [{'s': 15}]


def solve(s=14):
    return 7 - (s - (7 - 3) - (7 - 2))


def check(s=14):
    return next(t for t in range(1, 7) if t not in (4, 3) and (7 - 3) + (7 - t) + (7 - 2) == s)

