"""ข้อ 11 — 65 + 27 − 24.

``check`` gives the mangoes away first; g is the 24."""
PARAMS = {'g': 24}
ANSWER = 68
VARIANTS = [{'g': 36}]


def solve(g=24):
    return 65 + 27 - g


def check(g=24):
    return (65 - g) + 27

