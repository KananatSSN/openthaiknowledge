"""ข้อ 2 — with u = 2^x, 8u² − 33u + 4 = 0 gives u = 4 or 1/8, so x = 2 or −3: a = −3, b = 2 and 2a + b = −4.

The answer is 2a + b. ``solve`` solves the quadratic in u; ``check`` scans the exponential equation for sign changes."""

PARAMS = {'c': (8, -33, 4)}
ANSWER = -4
VARIANTS = [{'c': (2, -9, 4)}, {'c': (4, -17, 4)}, {'c': (16, -65, 4)}]


def solve(c=(8, -33, 4)):
    import math
    p, q, r = c
    d = math.sqrt(q * q - 4 * p * r)
    xs = sorted(math.log2((-q + s * d) / (2 * p)) for s in (1, -1))
    v = 2 * xs[0] + xs[1]
    return round(v) if abs(v - round(v)) < 1e-9 else v


def check(c=(8, -33, 4)):
    p, q, r = c
    f = lambda x: p * 4 ** x + q * 2 ** x + r
    xs = [-20 + i * 0.01 for i in range(4001)]
    roots = []
    for a, b in zip(xs, xs[1:]):
        if (f(a) > 0) != (f(b) > 0):
            for _ in range(100):
                m = (a + b) / 2
                a, b = (m, b) if (f(m) > 0) == (f(a) > 0) else (a, m)
            roots.append(a)
    v = 2 * roots[0] + roots[1]
    return round(v) if abs(v - round(v)) < 1e-6 else v
