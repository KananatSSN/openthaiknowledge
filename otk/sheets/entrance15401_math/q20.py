"""ข้อ 20 — The line is y = 3 − x; x² − 3x + c = 0 has one root when c = 9/4.

``check`` finds the greatest value of xy on the line."""
PARAMS = {'s': 3}                               # x + y = s
ANSWER = 9 / 4
VARIANTS = [{'s': 2}]


def solve(s=3):
    return s * s / 4


def check(s=3):
    return max(x * (s - x) for x in (k / 8 for k in range(-80, 81)))
