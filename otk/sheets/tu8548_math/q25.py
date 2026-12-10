"""ข้อ 25 — (10/3)x + 2y = 15 and 7.5/y − 7.5/x = ½ give x = 3, y = 2.5: x − y = 0.5.

The answer is x − y. Times are in minutes. ``check`` scans speeds."""

PARAMS = {'dist': 15, 'head1': 80, 'black1': 120, 'head2': 30}
ANSWER = 0.5
VARIANTS = [{'head2': 15}, {'head1': 60}, {'dist': 20}]
TOL = 1e-6


def solve(dist=15, head1=80, black1=120, head2=30):
    import math
    D, h1, b1, h2 = dist, head1 / 60, black1 / 60, head2 / 60
    # y = (D - (h1 + b1) x) / b1 ; (D/2)/y - (D/2)/x = h2  ->  quadratic in x
    a1 = h1 + b1
    # (D/2) b1 x - (D/2)(D - a1 x) = h2 x (D - a1 x)
    A2 = h2 * a1
    B2 = (D / 2) * b1 + (D / 2) * a1 - h2 * D
    C2 = -(D / 2) * D
    x = (-B2 + math.sqrt(B2 * B2 - 4 * A2 * C2)) / (2 * A2)
    y = (D - a1 * x) / b1
    return x - y


def check(dist=15, head1=80, black1=120, head2=30):
    D, h1, b1, h2 = dist, head1 / 60, black1 / 60, head2 / 60
    g = lambda x: (D / 2) / ((D - (h1 + b1) * x) / b1) - (D / 2) / x - h2
    lo, hi = 1e-6, D / (h1 + b1) - 1e-9
    for _ in range(300):
        m = (lo + hi) / 2
        if (g(lo) > 0) == (g(m) > 0):
            lo = m
        else:
            hi = m
    x = lo
    return x - (D - (h1 + b1) * x) / b1
