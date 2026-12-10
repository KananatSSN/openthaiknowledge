"""ข้อ 30 — with CB = 1, CA = k: a ray from C at angle φ meets AB at t = tan φ/(k + tan φ); DE : EB = 1 : 4 means t_D = (5/4)t_E, so
4(√3k + 1) = 5(k + 1), k = 1/(4√3 − 5) = (4√3 + 5)/23: a + b + c = 32.

The answer is a + b + c. ``r`` is DE : EB. ``solve`` rationalises; ``check`` bisects k in coordinates and searches a, b, c."""

PARAMS = {'r': (1, 4)}
ANSWER = 32
VARIANTS = [{'r': (1, 3)}, {'r': (1, 5)}, {'r': (2, 5)}]


def solve(r=(1, 4)):
    from math import gcd
    m, n = r
    a, b, c = m * n, m * (n + m), 3 * n * n - (n + m) ** 2
    g = gcd(gcd(a, b), c)
    return (a + b + c) // g


def check(r=(1, 4)):
    import math
    from math import gcd
    m, n = r
    t = lambda k, phi: math.tan(math.radians(phi)) / (k + math.tan(math.radians(phi)))
    lo, hi = 1e-6, 100.0
    for _ in range(300):
        k = (lo + hi) / 2
        ratio = (t(k, 45) - t(k, 30)) / t(k, 30)
        lo, hi = (lo, k) if ratio > m / n else (k, hi)
    k = lo
    for c in range(1, 200):
        for a in range(1, 200):
            b = round(k * c - a * math.sqrt(3))
            if b > 0 and abs((a * math.sqrt(3) + b) / c - k) < 1e-9 and gcd(gcd(a, b), c) == 1:
                return a + b + c
    return None
