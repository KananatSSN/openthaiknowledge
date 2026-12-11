"""ข้อ 1 — i⁻⁷ = i, i⁻⁵ = −i, i⁻³ = i, so z = 2i and |z²| = |z|² = 4.

z = Σ i^e over ``exps``. ``solve`` reduces each exponent mod 4; ``check`` computes the powers in complex floating
point."""

PARAMS = {'exps': (-7, -5, -3, 1)}
ANSWER = 4
TOL = 1e-9
VARIANTS = [{'exps': (-6, -2, 3, 5)}, {'exps': (-1, 2, 7)}, {'exps': (-9, -4, 0, 10, 11)}]


def solve(exps=(-7, -5, -3, 1)):
    unit = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
    re = sum(unit[e % 4][0] for e in exps)
    im = sum(unit[e % 4][1] for e in exps)
    return re * re + im * im


def check(exps=(-7, -5, -3, 1)):
    z = sum(1j ** e for e in exps)
    return abs(z * z)
