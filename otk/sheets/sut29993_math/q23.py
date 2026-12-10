"""ข้อ 23 — c ของทฤษฎีบทค่ามัชฌิมสำหรับ g = 3x² − 11x + 12 บน [lo, hi] = [0, 4]: for a quadratic c = (lo + hi)/2 = 2.

``check`` bisects g′(c) − (g(hi) − g(lo))/(hi − lo).
"""

PARAMS = {"lo": 0.0, "hi": 4.0}
ANSWER = 2.0
VARIANTS = [{"lo": 1.0}, {"hi": 6.0}, {"lo": -2.0, "hi": 1.0}]
TOL = 1e-9


def solve(lo=0.0, hi=4.0):
    return (lo + hi) / 2


def check(lo=0.0, hi=4.0):
    def g(x):
        return 3 * x * x - 11 * x + 12

    m = (g(hi) - g(lo)) / (hi - lo)

    def r(x):
        return 6 * x - 11 - m

    a, b = lo, hi
    for _ in range(200):
        mid = (a + b) / 2
        a, b = (a, mid) if r(a) * r(mid) <= 0 else (mid, b)
    return (a + b) / 2
