"""ข้อ 27 — P = (t, t): U_T = Σ |t − xᵢ| + |t − yᵢ| over the six values 2, 9, 5, 4, 11, 1, least for t between the middle two (4 and 5):
(11 + 9 + 5) − (1 + 2 + 4) = 18.

The answer is the least U_T. ``check`` scans t in steps of 0.01.
"""

PARAMS = {"pts": ((2, 9), (5, 4), (11, 1))}
ANSWER = 18.0
VARIANTS = [{"pts": ((0, 0), (1, 1), (2, 2))}, {"pts": ((3, 7), (8, 2), (5, 5))}, {"pts": ((10, -4), (0, 6), (2, 2))}]
TOL = 1e-9


def solve(pts=((2, 9), (5, 4), (11, 1))):
    v = sorted(c for p in pts for c in p)
    h = len(v) // 2
    return float(sum(v[h:]) - sum(v[:h]))


def check(pts=((2, 9), (5, 4), (11, 1))):
    def U(t):
        return sum(abs(t - x) + abs(t - y) for x, y in pts)
    return min(U(k / 100) for k in range(-2000, 2001))
