"""ข้อ 14 — TR = 8 · 9/4 = 18, and 9 · 18/2 = 81.

``check`` uses the line through P and Q; qs is the 8."""
PARAMS = {'qs': 8}
ANSWER = 81
TOL = 1e-06
VARIANTS = [{'qs': 6}]


def solve(qs=8):
    return qs * (9 / 4) ** 2 * 4 / 2


def check(qs=8):
    # P = (0, 0), S = (4, 0), R = (9, 0)
    n = 9000
    return sum(qs / 4 * 9 * (i + 0.5) / n * 9 / n for i in range(n))

