"""ข้อ 10 — 5, 12, 19, 26.

``check`` writes the days; f is the weekday of the 1st, with Sunday 0."""
PARAMS = {'f': 2}
ANSWER = 26
VARIANTS = [{'f': 4}]


def solve(f=2):
    return 1 + (6 - f) % 7 + 21


def check(f=2):
    return [d for d in range(1, 32) if (f + d - 1) % 7 == 6][3]

