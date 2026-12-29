"""ข้อ 19 — OA · OB = 7 and |OB|² = 29, so OD is 7/29 of OB.

``check`` halves for the point of OB nearest to A."""
PARAMS = {'a': (3, 4)}
ANSWER = 0.2413793103448276                     # OD as a multiple of OB
TOL = 1e-7
VARIANTS = [{'a': (4, 4)}, {'a': (2, 1)}]


def solve(a=(3, 4)):
    return (5 * a[0] - 2 * a[1]) / 29


def check(a=(3, 4)):
    def far(t):
        return (5 * t - a[0]) ** 2 + (-2 * t - a[1]) ** 2
    lo, hi = -10.0, 10.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if far(m + 1e-4) < far(m - 1e-4) else (lo, m)
    return lo
