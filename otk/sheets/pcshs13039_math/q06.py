"""ข้อ 1.6 — x² − kx + 100 > 0 for all x needs k² < 400, and x² − 12x + k² > 0 needs k² > 36: 7 ≤ |k| ≤ 19, 26 integers.

The answer is the count. ``check`` takes each quadratic's least value on a grid of half units, which contains the vertex."""

PARAMS = {'c': 100, 'b': 12}
ANSWER = 26
VARIANTS = [{'c': 64}, {'b': 8}, {'c': 400, 'b': 20}]


def solve(c=100, b=12):
    import math
    hi = math.isqrt(4 * c - 1) if 4 * c > 0 else -1          # k² < 4c
    lo = b // 2                                                # k² > (b/2)²
    return 2 * max(0, hi - lo) if b % 2 == 0 else None


def check(c=100, b=12):
    n = 0
    for k in range(-200, 201):
        xs = [i / 2 for i in range(-800, 801)]
        if min(x * x - k * x + c for x in xs) > 0 and min(x * x - b * x + k * k for x in xs) > 0:
            n += 1
    return n
