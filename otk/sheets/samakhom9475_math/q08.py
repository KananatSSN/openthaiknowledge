"""ข้อ 8 — With cosines 2k, 9k, 12k the identity cos²A + cos²B + cos²C + 2cos A cos B cos C = 1 gives k = 1/16: sines 6 : 5 : 4.

``check`` searches triangles with whole sides; the parameters are the ratio of the cosines."""
from fractions import Fraction
from math import gcd, sqrt

PARAMS = {'p': 2, 'q': 9, 'r': 12}
ANSWER = '6 : 5 : 4'
VARIANTS = [{'p': 7, 'q': 19, 'r': 25}]


def solve(p=2, q=9, r=12):
    lo, hi = 0.0, 1 / max(p, q, r)
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if k * k * (p * p + q * q + r * r) + 2 * k ** 3 * p * q * r < 1 else (lo, k)
    sines = [sqrt(1 - (lo * t) ** 2) for t in (p, q, r)]
    m = next(m for m in range(1, 50) if all(abs(s / sines[2] * m - round(s / sines[2] * m)) < 1e-6 for s in sines))
    return ' : '.join(str(round(s / sines[2] * m)) for s in sines)


def check(p=2, q=9, r=12):
    for a in range(1, 30):
        for b in range(1, a + 1):
            for c in range(1, b + 1):
                if a < b + c and gcd(a, b, c) == 1:
                    x, y, z = (Fraction(v * v + w * w - u * u, 2 * v * w) for u, v, w in ((a, b, c), (b, a, c), (c, a, b)))
                    if x * q == y * p and y * r == z * q and x > 0:
                        return f'{a} : {b} : {c}'
    raise ValueError('no triangle')
