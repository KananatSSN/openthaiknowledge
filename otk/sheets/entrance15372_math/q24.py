"""ข้อ 24 — f′ = 3x − 6 and f = 3x²/2 − 6x + 5.

``check`` tries whole numbers in f = 1.5x² + px + q."""
PARAMS = {'f2': -1, 'd1': -3}
ANSWER = 5
VARIANTS = [{'f2': 0}, {'d1': 1}]


def solve(f2=-1, d1=-3):
    return f2 - (6 + 2 * (d1 - 3))


def check(f2=-1, d1=-3):
    out, = [q for p in range(-40, 41) for q in range(-40, 41) if 3 + p == d1 and 6 + 2 * p + q == f2]
    return out
