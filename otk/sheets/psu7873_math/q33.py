"""ข้อ 33 — f(x) = 2 + 3/x applied four times is a Möbius map with the same fixed points as f: x² − 2x − 3 = 0, x = 3 or −1;
1/3 − 1 = −2/3.

The answer is the sum of reciprocals. ``a``, ``b`` from f(x) = a + b/x; ``k`` is the depth. ``solve`` uses f's fixed points;
``check`` composes the matrix exactly and solves its fixed-point quadratic."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': 3, 'k': 4}
ANSWER = -2 / 3
VARIANTS = [{'b': 8}, {'a': 3, 'b': 4}, {'k': 3}]
TOL = 1e-12


def solve(a=2, b=3, k=4):
    import math
    d = a * a + 4 * b
    roots = [(a + math.sqrt(d)) / 2, (a - math.sqrt(d)) / 2]
    return sum(1 / r for r in roots)


def check(a=2, b=3, k=4):
    import math
    M = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
    f = [[Fraction(a), Fraction(b)], [Fraction(1), Fraction(0)]]        # (a x + b)/x
    for _ in range(k):
        M = [[sum(f[i][t] * M[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
    (p, q), (r, s) = M                                                     # (p x + q)/(r x + s) = x
    A, B, C = r, s - p, -q
    d = B * B - 4 * A * C
    roots = [(-B + math.sqrt(d)) / (2 * A), (-B - math.sqrt(d)) / (2 * A)]
    return float(sum(1 / x for x in roots))
