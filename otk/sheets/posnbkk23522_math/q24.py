"""ข้อ 24 — with R = 2, CD sits at height √2 (radius = half-chord = height); EF at height h with h − √2 = √(4 − h²) gives
h = (√2 + √6)/2 and EF = 2(h − √2) = √6 − √2.

The answer is EF for AB = 2R. ``check`` finds both chords by bisection."""

PARAMS = {'R': 2.0}
ANSWER = 1.035276180410083
VARIANTS = [{'R': 1.0}, {'R': 5.0}, {'R': 3.0}]
TOL = 1e-9


def solve(R=2.0):
    import math
    return R * (math.sqrt(6) - math.sqrt(2)) / 2


def check(R=2.0):
    import math
    def bis(f, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(lo) * f(m) > 0 else (lo, m)
        return lo
    h1 = bis(lambda h: math.sqrt(R * R - h * h) - h, 0.0, R)
    h2 = bis(lambda h: math.sqrt(R * R - h * h) - (h - h1), h1, R)
    return 2 * math.sqrt(R * R - h2 * h2)
