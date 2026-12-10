"""ข้อ 23 — the non-real cube roots of 1 are −1/2 ± (√3/2)i, so b² = 3/4.

The answer is b² (a tuple if roots differ). ``solve`` uses sin²(2πk/n); ``check`` finds the roots by Newton's method from many starts."""

PARAMS = {'n': 3}
ANSWER = 0.75
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 8}]
TOL = 1e-9


def solve(n=3):
    import math
    vals = sorted({round(math.sin(2 * math.pi * k / n) ** 2, 12) for k in range(1, n) if abs(math.sin(2 * math.pi * k / n)) > 1e-12})
    return vals[0] if len(vals) == 1 else tuple(vals)


def check(n=3):
    import cmath
    roots = set()
    for i in range(36):
        z = 1.3 * cmath.exp(1j * (i * 10 + 3) * cmath.pi / 180)
        for _ in range(200):
            z -= (z ** n - 1) / (n * z ** (n - 1))
        if abs(z.imag) > 1e-9:
            roots.add(round(z.imag ** 2, 12))
    vals = sorted(roots)
    return vals[0] if len(vals) == 1 else tuple(vals)
