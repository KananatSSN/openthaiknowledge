"""ข้อ 5 — 5 − |3 − x| must be positive: −2 < x < 8.

The numbers are ``c`` = 5 and ``h`` = 3. The answer is the two ends. ``check`` walks out from x = 3 until the root fails."""
PARAMS = {'c': 5, 'h': 3}
ANSWER = (-2, 8)
VARIANTS = [{'c': 2}, {'h': -1}, {'c': 7, 'h': 0}]


def solve(c, h):
    return h - c, h + c


def check(c, h):
    ends = []
    for side in (-1, 1):
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if c - abs(h - (h + side * t)) > 0 else (lo, t)
        ends.append(h + side * lo)
    return tuple(ends)
