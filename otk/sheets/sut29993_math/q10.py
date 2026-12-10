"""ข้อ 10 — f = kx² − 1 (x ≤ c), k/(x − 1) (x > c), c = 3: continuity gives k(c² − 1/(c − 1)) = 1, k = 2/17.

``check`` bisects the jump f(c⁺) − f(c) in k.
"""

PARAMS = {"c": 3.0}
ANSWER = 2 / 17
VARIANTS = [{"c": 2.0}, {"c": 4.0}, {"c": 5.0}]
TOL = 1e-9


def solve(c=3.0):
    return 1 / (c * c - 1 / (c - 1))


def check(c=3.0):
    def jump(k):
        return k / (c - 1) - (k * c * c - 1)

    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if jump(lo) * jump(mid) <= 0 else (mid, hi)
    return (lo + hi) / 2
