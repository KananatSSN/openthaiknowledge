"""ข้อ 6 — AP/PB = 2/3 puts P two fifths of the way from A (7.45) to B (14.8): 7.45 + 0.4 × 7.35 = 10.39.

The answer is P. ``check`` bisects for AP/PB."""

PARAMS = {'A': 7.45, 'B': 14.8, 'r': (2, 3)}
ANSWER = 10.39
VARIANTS = [{'r': (1, 1)}, {'B': 20.0}, {'A': 1.0, 'r': (3, 1)}]
TOL = 1e-9


def solve(A=7.45, B=14.8, r=(2, 3)):
    return A + (B - A) * r[0] / (r[0] + r[1])


def check(A=7.45, B=14.8, r=(2, 3)):
    lo, hi = A, B
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (m - A) * r[1] < (B - m) * r[0] else (lo, m)
    return lo
