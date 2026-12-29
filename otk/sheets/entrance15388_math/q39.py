"""ข้อ 39 — AB is a diameter, 6, and C is 3 from the line 4x + 3y = 5.

``check`` finds A and B and uses the corner formula."""
PARAMS = {'C': (-1, -2)}
ANSWER = 9
VARIANTS = [{'C': (0, 0)}, {'C': (1, -3)}]


def solve(C=(-1, -2)):
    return 3 * abs(4 * C[0] + 3 * C[1] - 5) / 5


def check(C=(-1, -2)):
    lo, hi = 0.0, 100.0
    for _ in range(200):                        # step along the line to the circle
        t = (lo + hi) / 2
        x, y = 2 + 3 * t, -1 - 4 * t
        lo, hi = (t, hi) if x * x + y * y - 4 * x + 2 * y - 4 < 0 else (lo, t)
    A, B = (2 + 3 * lo, -1 - 4 * lo), (2 - 3 * lo, -1 + 4 * lo)
    return abs((A[0] - C[0]) * (B[1] - C[1]) - (A[1] - C[1]) * (B[0] - C[0])) / 2
