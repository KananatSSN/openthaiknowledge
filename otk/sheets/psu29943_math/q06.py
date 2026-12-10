"""ข้อ 6 — right angle at B, AC = 7, DC = 5, ∠BAD = 30°: with AB = c, BD = c/√3 and c² + (c/√3 + 5)² = 49 gives c = 3√3/2, BD = 3/2,
area ABD = 9√3/8.

The answer is the area. ``solve`` uses the quadratic in c; ``check`` bisects c against AC."""

PARAMS = {'ac': 7, 'dc': 5, 'bad': 30.0}
ANSWER = 9 * 3 ** 0.5 / 8
VARIANTS = [{'ac': 8}, {'dc': 4}, {'bad': 45.0, 'ac': 10}]
TOL = 1e-9


def solve(ac=7, dc=5, bad=30.0):
    import math
    t = math.tan(math.radians(bad))
    a, b, c0 = 1 + t * t, 2 * dc * t, dc * dc - ac * ac
    c = (-b + math.sqrt(b * b - 4 * a * c0)) / (2 * a)
    return c * c * t / 2


def check(ac=7, dc=5, bad=30.0):
    import math
    t = math.tan(math.radians(bad))
    lo, hi = 0.0, float(ac)
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.hypot(m, m * t + dc) < ac else (lo, m)
    return lo * lo * t / 2
