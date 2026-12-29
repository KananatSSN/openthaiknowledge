"""ข้อ 7 — log 64/log 4 = 3, and u² − 6u − 27 = 0 with u = 3ˣ gives u = 9, x = 2; the sum is 5.

The equations are log(log M) − log(log m) = log x and 9ˣ + 3ˣ⁺¹ = 3ˣ⁺² + c.
``check`` bisects both."""
import math

PARAMS = {'M': 64, 'm': 4, 'c': 27}
ANSWER = 5
VARIANTS = [{'M': 256}, {'c': 16}, {'M': 32, 'm': 2, 'c': 72}]


def solve(M=64, m=4, c=27):
    u = 3 + math.sqrt(9 + c)
    return sum({round(math.log(M) / math.log(m), 12), round(math.log(u, 3), 12)})


def check(M=64, m=4, c=27):
    def root(g, lo, hi):
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if g(mid) < 0 else (lo, mid)
        return (lo + hi) / 2

    first = root(lambda x: math.log10(x) + math.log10(math.log10(m)) - math.log10(math.log10(M)), 0.1, 50)
    second = root(lambda x: 9 ** x + 3 ** (x + 1) - 3 ** (x + 2) - c, 1, 6)
    return first if abs(first - second) < 1e-9 else first + second
