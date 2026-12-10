"""ข้อ 1.19 — (3a² + 6ab − 4b²)(a + 3b) = 3a³ + 15a²b + 14ab² − 12b³ = m − n (option 2).

The answer is the option. ``a``, ``b`` are sample values. ``check`` expands with numpy polynomials in a for a fixed b."""

PARAMS = {'a': 2, 'b': 3}
ANSWER = 2
VARIANTS = [{'a': 5}, {'b': -1}, {'a': -3, 'b': 7}]
NOTE = 'Option 3, (m + n)², has degree 6 and never matches.'


def solve(a=2, b=3):
    m = 3 * (a ** 3 + 5 * a * a * b)
    n = 2 * (-7 * a * b * b + 6 * b ** 3)
    v = (3 * a * a + 6 * a * b - 4 * b * b) * (a + 3 * b)
    opts = [m + 2 * n, m - n, (m + n) ** 2, m + n]
    hit = [i + 1 for i, o in enumerate(opts) if o == v]
    return hit[0] if len(hit) == 1 else tuple(hit)


def check(a=2, b=3):
    import numpy as np
    prod = np.polymul([3, 6 * b, -4 * b * b], [1, 3 * b])
    m = np.array([3, 15 * b, 0, 0])
    n = np.array([0, 0, -14 * b * b, 12 * b ** 3])
    opts = [m + 2 * n, m - n, None, m + n]
    hit = [i + 1 for i, o in enumerate(opts) if o is not None and np.allclose(o, prod)]
    del a
    return hit[0] if len(hit) == 1 else tuple(hit)
