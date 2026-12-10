"""ข้อ 2.3 — a³ + 8/a³ = 40 and t = a + 2/a satisfies t³ − 6t = 40, so t = 4 and t − 2 = 2.

The answer is a + 2/a − 2. ``check`` finds a numerically."""

PARAMS = {'sq': 1600}
ANSWER = 2
VARIANTS = [{'sq': 81}, {'sq': 9025}, {'sq': 32400}]
NOTE = 'Variants have a whole t (t = 3, 5, 6).'


def solve(sq=1600):
    import math
    s = math.isqrt(sq)
    t = 2
    while t ** 3 - 6 * t < s:
        t += 1
    assert t ** 3 - 6 * t == s
    return t - 2


def check(sq=1600):
    import math
    s = math.sqrt(sq)
    f = lambda a: a ** 3 + 8 / a ** 3 - s
    lo, hi = math.sqrt(2) * 1.0000001, 100.0
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    v = lo + 2 / lo - 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
