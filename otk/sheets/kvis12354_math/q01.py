"""ข้อ 1 (MWIT ’63) — 2√(3 − 3√(3/4)) = √(12 − 6√3) = √(12 − 2√27); 9 + 3 = 12 and 9 · 3 = 27, so it is √9 − √3: m = 9, n = 3 and
m + 2n = 15.

The answer is m + 2n for √m − √n = 2√(k − k√r) with positive integers m > n. ``solve`` denests through m + n = 4k, mn = 4k²r;
``check`` searches integer pairs numerically."""

PARAMS = {'k': 3, 'r': (3, 4)}
ANSWER = 15
VARIANTS = [{'k': 1}, {'k': 5}, {'k': 3, 'r': (8, 9)}]
NOTE = 'm and n are read as positive integers, as the transcript does.'


def solve(k=3, r=(3, 4)):
    import math
    from fractions import Fraction
    s, p = 4 * k, 4 * k * k * Fraction(*r)
    assert p.denominator == 1
    d = s * s - 4 * int(p)
    rt = math.isqrt(d)
    assert rt * rt == d
    m, n = (s + rt) // 2, (s - rt) // 2
    return m + 2 * n


def check(k=3, r=(3, 4)):
    import math
    v = 2 * math.sqrt(k - k * math.sqrt(r[0] / r[1]))
    for m in range(1, 2000):
        for n in range(1, m):
            if abs(math.sqrt(m) - math.sqrt(n) - v) < 1e-9:
                return m + 2 * n
    return None
