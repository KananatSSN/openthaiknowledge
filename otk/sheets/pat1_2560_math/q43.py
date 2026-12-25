"""ข้อ 43 — with u = 2ˣ, v = 2^√x: (u − 4v)(u + v) = 0, so x = 2 + √x, √x = 2 and x = 4.

The equation is 4ˣ − q·4^√x = p·2^(x + √x). ``check`` scans it for roots x ≥ 0."""
import math

PARAMS = {'p': 3, 'q': 4}
ANSWER = 4
VARIANTS = [{'p': 6, 'q': 16}, {'p': 14, 'q': 32}, {'p': 1, 'q': 2}]


def solve(p, q):
    r = (p + math.sqrt(p * p + 4 * q)) / 2               # u = r v
    return ((1 + math.sqrt(1 + 4 * math.log2(r))) / 2) ** 2


def check(p, q):
    g = lambda x: 4 ** x - q * 4 ** math.sqrt(x) - p * 2 ** (x + math.sqrt(x))
    xs = [k / 40 + 0.0003 for k in range(600)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            total += a
    return total
