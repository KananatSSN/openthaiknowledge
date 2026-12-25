"""ข้อ 34 — a = bᵃ⁻¹, and b = ab³ᵃ becomes b⁴ᵃ⁻² = 1, so a = ½ and b = 4: 10 + 56 = 66.

The second equation is b = ab^(ma). ``check`` takes b from the first equation and scans the second for a."""
import math

PARAMS = {'m': 3}
ANSWER = 66
TOL = 1e-6
VARIANTS = [{'m': 2}, {'m': 4}, {'m': 7}]


def solve(m):
    a = 2 / (m + 1)
    return 20 * a + 14 * a ** (1 / (a - 1))


def check(m):
    ln_b = lambda a: math.log(a) / (a - 1)
    g = lambda a: math.log(a) + (m * a - 1) * ln_b(a)
    xs = [0.0503 + k / 500 for k in range(1500)]
    roots = []
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(60):
                a = (p + q) / 2
                p, q = (a, q) if g(a) * g(p) > 0 else (p, a)
            roots.append(p)
    # a = 1 (where ln_b has a gap) would need b = b^m, impossible for b > 1
    return 20 * roots[0] + 14 * math.exp(ln_b(roots[0])) if len(roots) == 1 else None
