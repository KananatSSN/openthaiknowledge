"""ข้อ 27 — for ⌈x⌉ = n, x² = −5n − 4: n = −1, −2, −3 and −4 give −1, −√6, −√11 and −4.

``b`` and ``c`` are the 5 and 4. The answer lists the roots from the smallest. ``check`` works through each interval (n − 1, n]."""
import math

PARAMS = {'b': 5, 'c': 4}
ANSWER = (-4, -math.sqrt(11), -math.sqrt(6), -1)
VARIANTS = [{'b': 4, 'c': 3}, {'b': 7, 'c': 10}, {'b': -3, 'c': -1}]


def solve(b, c):
    out = []
    for n in range(-60, 61):
        v = -b * n - c
        if v >= 0:
            for x in {-math.sqrt(v), math.sqrt(v)}:
                if math.ceil(x) == n:
                    out.append(x)
    return tuple(sorted(out))


def check(b, c):
    out = []
    for n in range(-60, 61):
        g = lambda x: x * x + b * n + c                   # one-way on the interval
        if g(n) == 0:
            out.append(n)
        elif g(n - 1) * g(n) < 0:
            p, q = n - 1, n
            for _ in range(80):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            out.append(p)
    return tuple(out)
