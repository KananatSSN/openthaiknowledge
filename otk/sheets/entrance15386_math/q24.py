"""ข้อ 24 — f′(1) = 2 and f′ = x² − x + 2.

``check`` steps the slope back from 1 to 0."""
PARAMS = {'m': 2}                               # the line x + my − 1 = 0
ANSWER = 2
VARIANTS = [{'m': 3}, {'m': -1}]


def solve(m=2):
    return m


def check(m=2):
    slope, n = -1 / (-1 / m), 1000              # at right angles to −1/m
    for i in range(n):
        slope -= (2 * (1 - (i + 0.5) / n) - 1) / n
    return round(slope, 9)
