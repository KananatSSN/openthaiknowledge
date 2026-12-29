"""ข้อ 16 — With u = 2ˣ: 2u² − 9u/2 + 1 = 0, u = 2 or 1/4, x = 1 or −2, the roots of option 4.

``check`` finds the roots of all five equations as printed."""
from math import log, log2, sqrt

PARAMS = {'b': 4.5, 'c': 1}                     # 2u² − bu + c = 0
ANSWER = '4'
VARIANTS = [{'b': 4 + sqrt(2), 'c': 2 * sqrt(2)}]


def solve(b=4.5, c=1):
    d = sqrt(b * b - 8 * c)
    r = sorted(log2((b + e) / 4) for e in (d, -d))
    opts = ((-sqrt(1004 / 3), sqrt(1004 / 3)), (-0.5, 1), (1,), (-2, 1))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if len(o) == 2 and all(abs(p - q) < 1e-9 for p, q in zip(o, r)))


def check(b=4.5, c=1):
    def logs(x, bases):
        for a in bases:
            if x <= 0:
                return None
            x = log(x) / log(a)
        return x
    F = (lambda x: 2 ** (2 * x + 1) - b * 2 ** x + c, lambda x: logs(3 * x * x - 4, (10, 3, 4)),
         lambda x: logs((1 / (2 * x * x - x + 1)) ** (1 / 3), (1 / 2, 1 / 3, 1 / 4)),
         lambda x: 3 ** (2 * x - 3) + 2 * 3 ** (x - 2) - 1, lambda x: sqrt(((3 * x - 2) ** 2) ** (1 / 3) * (x + 1) ** 2) - 2)

    def roots(f):
        r = []
        for k in range(-2000, 2000):
            u, v = (k + 0.37) / 100, (k + 1.37) / 100
            p, q = f(u), f(v)
            if p is not None and q is not None and p * q < 0:
                for _ in range(60):
                    m = (u + v) / 2
                    if f(u) * f(m) <= 0:
                        v = m
                    else:
                        u = m
                r.append(round(u, 6))
        return r
    R = [roots(f) for f in F]
    return ', '.join(str(i) for i, r in enumerate(R[1:], 1) if r == R[0])
