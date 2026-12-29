"""ข้อ 16 — x² + 128/x is least when x³ = 64: x = 4, height 2, area 16 + 32 = 48.

``check`` searches for the minimum."""
PARAMS = {'V': 32}
ANSWER = 48
VARIANTS = [{'V': 108}]


def solve(V=32):
    return 3 * (2 * V) ** (2 / 3)


def check(V=32):
    def paper(x):
        return x * x + 4 * x * (V / (x * x))
    lo, hi = 0.1, 100.0
    for _ in range(200):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, v) if paper(u) < paper(v) else (u, hi)
    return paper(lo)
