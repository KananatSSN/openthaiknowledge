"""ข้อ 21 — f⁻¹ = {(−2, 3), (1, 2), (5, −2)} means f(3) = −2, so g(−2) = g(f(3)) = 2(3 + 1)² = 32.

The answer is g(at). ``solve`` flips the pairs; ``check`` composes over f's whole graph."""

PARAMS = {'finv': ((-2, 3), (1, 2), (5, -2)), 'at': -2}
ANSWER = 32
VARIANTS = [{'at': 1}, {'at': 5}, {'finv': ((-2, 0), (1, 2), (5, -2))}]


def solve(finv=((-2, 3), (1, 2), (5, -2)), at=-2):
    x = dict(finv)[at]
    return 2 * (x + 1) ** 2


def check(finv=((-2, 3), (1, 2), (5, -2)), at=-2):
    f = {x: y for y, x in finv}
    g = {f[x]: 2 * (x + 1) ** 2 for x in f}
    return g[at]
