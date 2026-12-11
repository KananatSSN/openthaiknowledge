"""ข้อ 18 — with u = 2ˣ: u² − (65/2)u + 16 = 0, so u = 32 or 1/2 and x = 5 or −1: the sum is 4 (= log₂ 16, the product
of the u's).

4ˣ + c = k·2^(x − s). ``check`` bisects the original equation in x."""
import math

PARAMS = {'c': 16, 'k': 65, 's': 1}
ANSWER = 4
TOL = 1e-9
VARIANTS = [{'c': 8, 'k': 9, 's': 0}, {'c': 32, 'k': 33}, {'c': 2, 'k': 4, 's': 0}]


def solve(c=16, k=65, s=1):
    m = k / 2 ** s
    if m * m - 4 * c <= 0 or c <= 0:
        return None
    return math.log2(c)                    # both roots u are positive; Σx = log₂(u₁u₂)


def check(c=16, k=65, s=1):
    h = lambda x: 4 ** x + c - k * 2 ** (x - s)
    xs = [-40 + j / 100 for j in range(8001)]
    roots = []
    for lo, hi in zip(xs, xs[1:]):
        if h(lo) == 0:
            roots.append(lo)
        elif h(lo) * h(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if h(lo) * h(mid) <= 0 else (mid, hi)
            roots.append((lo + hi) / 2)
    return sum(roots)
