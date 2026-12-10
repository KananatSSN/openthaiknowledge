"""ข้อ 21 — with side s and D at the origin, the circle's centre is (r, r) and G = (s/2, s/2); √2(s/2 − r) = r gives s = r(2 + √2) =
(2√2 − 2)(2 + √2) = 2√2, so the area is 8.

The answer is the area for radius r = p√2 − q. ``check`` finds s by bisection on the tangency condition."""

PARAMS = {'p': 2, 'q': 2}
ANSWER = 8
VARIANTS = [{'p': 3, 'q': 2}, {'p': 4, 'q': 4}, {'p': 1, 'q': 1}]
TOL = 1e-9


def solve(p=2, q=2):
    import math
    r = p * math.sqrt(2) - q
    s = r * (2 + math.sqrt(2))
    v = s * s
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(p=2, q=2):
    import math
    r = p * math.sqrt(2) - q
    lo, hi = 2 * r, 100.0
    for _ in range(200):
        s = (lo + hi) / 2
        gap = math.hypot(s / 2 - r, s / 2 - r) - r
        lo, hi = (lo, s) if gap > 0 else (s, hi)
    v = lo * lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
