"""ข้อ 12 — (x − 2)²/6 + y²/2 = 1 has c = 2; the lines are 4 sin 45° apart.

``check`` finds the focus as the point as far from the top as half the long axis."""
PARAMS = {'r': 2}                               # x² − 4x + 3y² − r = 0
ANSWER = 2.8284271247461903
VARIANTS = [{'r': 8}, {'r': 23}]


def solve(r=2):
    return (2 * (r + 4) * 2 / 3) ** 0.5


def check(r=2):
    a, b = (r + 4) ** 0.5, ((r + 4) / 3) ** 0.5
    lo, hi = 0.0, a
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if (c * c + b * b) ** 0.5 < a else (lo, c)
    # y = x − (2 − c) and y = x − (2 + c)
    return abs((2 + lo) - (2 - lo)) / 2 ** 0.5
