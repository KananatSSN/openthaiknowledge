"""ข้อ 28 — 2^(x+y) = 3 and x − y = 2 give 4ˣ = 12 and 4ʸ = 3/4: 51/4.

``check`` finds y by bisection; r is the real part 3."""
PARAMS = {'r': 3}
ANSWER = 51 / 4
VARIANTS = [{'r': 5}]


def solve(r=3):
    return r * 4 + r / 4


def check(r=3):
    lo, hi = -20.0, 20.0
    for _ in range(100):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if 2 ** (2 * y + 2) < r else (lo, y)
    return 4 ** (lo + 2) + 4 ** lo
