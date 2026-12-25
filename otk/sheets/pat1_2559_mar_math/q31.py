"""ข้อ 31 — with m = |x|: (3ᵐ⁺¹ − 1)(5ᵐ − 25) = 0, so m = 2 and x = ±2; the greatest value of 3ˣ + 5ˣ is 9 + 25 = 34.

25 is ``c``. ``check`` scans the printed equation for its roots of both signs."""
import math

PARAMS = {'c': 25}
ANSWER = 34
TOL = 1e-7
VARIANTS = [{'c': 5}, {'c': 125}, {'c': 10}]


def solve(c):
    m = math.log(c, 5)
    return 3 ** m + 5 ** m


def check(c):
    g = lambda x: c + 3 * 15 ** abs(x) - 5 ** abs(x) - c * 3 ** (abs(x) + 1)
    xs = [-5 + k / 50 + 0.0007 for k in range(500)]
    values = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(70):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            values.append(3 ** a + 5 ** a)
    return max(values) if len(values) == 2 else None
