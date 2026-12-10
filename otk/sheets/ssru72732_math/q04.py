"""ข้อ 1.4 — lim_{(x,y)→(0,0)}(x² − y² + a)/(ax + y + 2) = a/2 = L (L = 4): a = 2L = 8.

The answer is a. ``check`` evaluates the quotient next to the origin and bisects on a for the value L.
"""

PARAMS = {"L": 4.0}
ANSWER = 8.0
VARIANTS = [{"L": 1.0}, {"L": -3.0}, {"L": 0.5}]
TOL = 1e-8


def solve(L=4.0):
    return 2 * L


def check(L=4.0):
    def lim(a):
        x, y = 1e-9, -2e-9
        return (x * x - y * y + a) / (a * x + y + 2)

    lo, hi = -1000.0, 1000.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lim(mid) < L else (lo, mid)
    return (lo + hi) / 2
