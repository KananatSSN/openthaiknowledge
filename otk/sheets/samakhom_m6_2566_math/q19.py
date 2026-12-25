"""ข้อ 19 — 34² − 999.9999 = 156.0001 = 12.49², so x = 34 ± 12.49: 21.51 and 46.49.

``s`` and ``p`` are the 68 and 999.9999. ``check`` uses bisection on each side of 34."""
import math

PARAMS = {'s': 68, 'p': 999.9999}
ANSWER = (21.51, 46.49)
VARIANTS = [{'s': 70}, {'p': 1000}, {'s': 12, 'p': 11}]


def solve(s, p):
    d = math.sqrt(s * s / 4 - p)
    return s / 2 - d, s / 2 + d


def check(s, p):
    out = []
    for far in (-1000.0, 1000.0):
        a, b = s / 2, far
        for _ in range(200):
            x = (a + b) / 2
            a, b = (x, b) if x * x - s * x + p < 0 else (a, x)
        out.append(a)
    return tuple(out)
