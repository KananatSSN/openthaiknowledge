"""ข้อ 39 — f′ = 3x² + 4x + c with f′(2) = 19 gives c = −1; f = x³ + 2x² − x + 5 and f(1) = 7.

The slope at (2, 19) is ``slope``. ``check`` steps back from 2 to 1."""
PARAMS = {'slope': 19}
ANSWER = 7
VARIANTS = [{'slope': 20}, {'slope': 0}, {'slope': 11}]


def solve(slope):
    c = slope - 20
    return 19 - (8 + 8 + 2 * c) + 3 + c


def check(slope):
    # f(1) = f(2) − f′(2) + f″(2)/2 − f‴/6, exact for a cubic
    return 19 - slope + (6 * 2 + 4) / 2 - 6 / 6
