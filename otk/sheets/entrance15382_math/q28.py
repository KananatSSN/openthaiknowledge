"""ข้อ 28 — g′(3) = 2 · 3 · 2 + 9 · 3.

``check`` takes a small quotient with a straight f."""
PARAMS = {'f': 2, 'df': 3}
ANSWER = 39
TOL = 1e-6
VARIANTS = [{'f': 1}, {'df': -1}]


def solve(f=2, df=3):
    return 6 * f + 9 * df


def check(f=2, df=3):
    h = 1e-5
    return ((3 + h) ** 2 * (f + df * h) - (3 - h) ** 2 * (f - df * h)) / (2 * h)
