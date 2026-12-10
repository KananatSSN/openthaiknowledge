"""ข้อ 1.17 — with FD = u and BE = w, similar corner triangles give uw = 49, and (7 + u)² + (7 + w)² = 24² gives (u + w)² + 14(u + w) = 576,
so u + w = 18 and the two areas sum to 7·18/2 = 63.

The answer is the sum of the areas for square area S and hypotenuse h. ``check`` bisects on u."""

PARAMS = {'S': 49, 'h': 24}
ANSWER = 63
VARIANTS = [{'S': 36, 'h': 20}, {'S': 16, 'h': 13}, {'S': 64, 'h': 30}]
TOL = 1e-6


def solve(S=49, h=24):
    import math
    s = math.sqrt(S)
    t = -s + math.sqrt(s * s + h * h)
    v = s * t / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(S=49, h=24):
    import math
    s = math.sqrt(S)
    g = lambda u: math.hypot(s + u, s + S / u) - h
    lo, hi = 1e-9, s            # u <= s on this branch, g decreasing toward u = s
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    u = lo
    v = s * u / 2 + s * (S / u) / 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
