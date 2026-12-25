"""ข้อ 20 — (x − 2)(a − x) = 9 has one root when the greatest value ((a − 2)/2)² is 9: a = 8.

``c`` is the 2 of x − 2 and ``e`` the 2 on the right. ``check`` narrows a by the greatest value of the left side."""
import math

PARAMS = {'c': 2, 'e': 2}
ANSWER = 8
TOL = 1e-6
VARIANTS = [{'c': 5}, {'e': 4}, {'c': -1, 'e': 1}]


def solve(c, e):
    return c + 2 * math.sqrt(3 ** e)


def check(c, e):
    def top(a):
        lo, hi = c, a
        g = lambda x: math.log(max(x - c, 1e-300), 3) + math.log(max(a - x, 1e-300), 3)
        for _ in range(80):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (p, hi) if g(p) < g(q) else (lo, q)
        return g(lo)
    lo, hi = c + 1e-6, c + 200.0
    for _ in range(80):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if top(a) < e else (lo, a)
    return lo
