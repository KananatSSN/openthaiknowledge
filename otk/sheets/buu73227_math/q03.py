"""ข้อ 3 — กราฟของ y = x − |x − a| (a = 3): 2x − a for x < a, the constant a for x ≥ a: a corner (a, a) = (3, 3), x-intercept a/2,
y-intercept −a.

A sketch with no printed answer; recorded as (corner, x-intercept, y-intercept). ``check`` evaluates and bisects.
"""

PARAMS = {"a": 3.0}
ANSWER = ((3.0, 3.0), 1.5, -3.0)
VARIANTS = [{"a": 1.0}, {"a": 5.0}, {"a": 0.5}]
TOL = 1e-9
NOTE = "A sketch, with no printed answer; recorded as the key features that fix it."


def solve(a=3.0):
    return ((a, a), a / 2, -a)


def check(a=3.0):
    def y(x):
        return x - abs(x - a)

    lo, hi = -100.0, a
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if y(mid) < 0 else (lo, mid)
    return ((a, y(a)), (lo + hi) / 2, y(0.0))
