"""ข้อ 5 — log₈ x − log₂(2x) = −2 is (1/3)L − 1 − L = −2 with L = log₂ x, so L = 3/2 and x = 2√2 ≈ 2.83, in [2, 3) (option 2).

The answer is x. ``check`` bisects the left side."""

PARAMS = {'base': 8, 'rhs': -2}
ANSWER = 2 ** 1.5
VARIANTS = [{'rhs': -3}, {'base': 4}, {'base': 16, 'rhs': -1}]
TOL = 1e-9


def solve(base=8, rhs=-2):
    import math
    k = math.log2(base)
    L = (rhs + 1) / (1 / k - 1)
    return 2 ** L


def check(base=8, rhs=-2):
    import math
    f = lambda x: math.log(x, base) - math.log2(2 * x) - rhs
    lo, hi = 1e-6, 1e6
    for _ in range(300):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
    return lo
