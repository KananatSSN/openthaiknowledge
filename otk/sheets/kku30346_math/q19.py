"""ข้อ 19 — f∘g = g∘f gives 3m + 6 = 6n + 3; g⁻¹(5) = 2/n and f(2/n) = 18 gives m = 6n. So n = −1/4, m = −3/2 and m + n = −7/4.

The answer is m + n. ``solve`` eliminates; ``check`` searches rational n and tests both conditions."""

from fractions import Fraction

PARAMS = {'c': (6, 3), 'at': 5, 'val': 18}
ANSWER = -7 / 4
VARIANTS = [{'val': 12}, {'at': 7}, {'c': (4, 1)}]


def solve(c=(6, 3), at=5, val=18):
    p, q = c                                      # f = mx + p, g = nx + q
    # m q + p = n p + q  and  m (at − q)/n + p = val  ->  m = n (val − p)/(at − q)
    k = Fraction(val - p, at - q)
    n = Fraction(q - p) / (k * q - p)
    return float(k * n + n)


def check(c=(6, 3), at=5, val=18):
    p, q = c
    hits = set()
    for den in range(1, 41):
        for num in range(-200, 201):
            n = Fraction(num, den)
            if n == 0:
                continue
            m = (n * p + q - p) / q
            if m * (Fraction(at - q) / n) + p == val:
                hits.add(m + n)
    return float(hits.pop()) if len(hits) == 1 else None
