"""ข้อ 9 — 5x² − 23x + 3 < −x − 5: 5x² − 22x + 8 < 0, A = (2/5, 4). Only (1/4, 4) of choice 2 holds it.

The left exponent is 5x² − ``m``x + 3. The answer lists the choices that hold A. ``check`` tests points of a fine grid."""
import math

PARAMS = {'m': 23}
ANSWER = (2,)
VARIANTS = [{'m': 15}, {'m': 18}, {'m': 25}]
ENDS = ((1 / 5, 3), (1 / 4, 4), (1 / 2, 5), (-1, 3))


def solve(m):
    b = m - 1
    root = math.sqrt(b * b - 160)
    lo, hi = (b - root) / 10, (b + root) / 10
    return tuple(i for i, (u, v) in enumerate(ENDS, 1) if u <= lo + 1e-12 and hi <= v + 1e-12)


def check(m):
    A = [k / 1000 for k in range(-3000, 9000)
         if (5 * (k / 1000) ** 2 - m * k / 1000 + 3) * math.log(0.6) > (k / 1000 + 5) * math.log(5 / 3) + 1e-9]
    assert A
    inside = (lambda x: (5 * x - 1) * (x - 3) < 0, lambda x: (4 * x - 1) * (x - 4) < 0,
              lambda x: (2 * x - 1) * (x - 5) < 0, lambda x: abs(x - 1) < 2)
    return tuple(i for i, f in enumerate(inside, 1) if all(f(x) for x in A))
