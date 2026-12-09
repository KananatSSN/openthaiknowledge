"""ข้อ 4 — log₉ x − log₃ 3x = 0 is L/2 − 1 − L = 0 with L = log₃ x, so L = −2 and x = 1/9, in [0, 2] (option 1).

The answer is x. ``check`` bisects the left side."""

PARAMS = {'base': 9, 'rhs': 0}
ANSWER = 1 / 9
VARIANTS = [{'rhs': -1}, {'base': 27}, {'base': 81, 'rhs': 1}]
TOL = 1e-9


def solve(base=9, rhs=0):
    import math
    k = math.log(base, 3)
    L = (rhs + 1) / (1 / k - 1)
    return 3 ** L


def check(base=9, rhs=0):
    import math
    f = lambda x: math.log(x, base) - math.log(3 * x, 3) - rhs
    lo, hi = 1e-9, 1e9
    for _ in range(300):
        m = math.sqrt(lo * hi)
        lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
    return lo
