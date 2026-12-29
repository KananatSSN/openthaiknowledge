"""ข้อ 43 — The middle height is 525/3 = 175, and the outer two add to 350 cm.

Three consecutive odd numbers with sum s. ``check`` searches."""

PARAMS = {'s': 525}
ANSWER = 350
VARIANTS = [{'s': 495}, {'s': 501}, {'s': 429}]


def solve(s=525):
    return 2 * s / 3


def check(s=525):
    return next(n + n + 4 for n in range(1, s, 2) if n + (n + 2) + (n + 4) == s)
