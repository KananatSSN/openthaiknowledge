"""ข้อ 23 — with u = 2^(log x): u/2 + 1/u = 33/8, so u = 8 or ¼, and log x = 3 or −2: x = 1000 or 0.01.

``v`` is the 4.125. ``check`` uses bisection on the printed left side."""
import math

PARAMS = {'v': 4.125}
ANSWER = (0.01, 1000)
VARIANTS = [{'v': 3}, {'v': 2.25}, {'v': 1.5}]


def solve(v):
    d = math.sqrt(v * v - 2)
    return 10 ** math.log2(v - d), 10 ** math.log2(v + d)


def check(v):
    left = lambda x: 2 ** (math.log10(x) - 1) + x ** -math.log10(2)
    out = []
    for far in (-10.0, 10.0):                             # the least value is at log x = ½
        a, b = 0.5, far
        for _ in range(200):
            m = (a + b) / 2
            a, b = (m, b) if left(10 ** m) < v else (a, m)
        out.append(10 ** a)
    return tuple(out)
