"""ข้อ 11 — 9t² − 28t + 3 = 0, t = 3 or 1/9: x = 1 or −2. x² − x = x + 3 gives x = 3 (−1 is outside the domain). The sum is 2.

The 3 of log(x + 3) is ``c``. ``check`` scans both equations."""
import math

PARAMS = {'c': 3}
ANSWER = 2
TOL = 1e-6
VARIANTS = [{'c': 8}, {'c': 0}, {'c': 15}]


def solve(c):
    return 1 - 2 + 1 + math.sqrt(1 + c)


def check(c):
    def roots(g, lo, hi):
        n, out = 7001, []
        xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
        for a, b in zip(xs, xs[1:]):
            if g(a) * g(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                out.append(a)
        return out
    A = roots(lambda x: 3 ** (2 * x + 2) - 28 * 3 ** x + 3, -5.01, 5)
    B = roots(lambda x: math.log(x) + math.log(x - 1) - math.log(x + c), 1.0001, 50)
    return sum(A) + sum(x for x in B if all(abs(x - y) > 1e-6 for y in A))
