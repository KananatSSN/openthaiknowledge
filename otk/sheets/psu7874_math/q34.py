"""ข้อ 34 — the roots of zⁿ = w (|w| = 1) are unit vectors 360°/n apart; the triangle Z₁OZ₂ is largest when two roots are 90°
apart, which happens for n = 8 (option 4).

The answer is the option. ``ns`` are the options' n. ``check`` computes the roots with cmath."""

PARAMS = {'ns': (5, 6, 7, 8, 9)}
ANSWER = 4
VARIANTS = [{'ns': (3, 5, 7, 9, 11)}, {'ns': (4, 6)}, {'ns': (10, 12, 14)}]


def solve(ns=(5, 6, 7, 8, 9)):
    import math
    best = [max(abs(math.sin(2 * math.pi * k / n)) for k in range(1, n)) / 2 for n in ns]
    top = max(best)
    good = [i + 1 for i, b in enumerate(best) if abs(b - top) < 1e-12]
    return good[0] if len(good) == 1 else tuple(good)


def check(ns=(5, 6, 7, 8, 9)):
    import cmath
    w = (1 + 2j) / 5 ** 0.5
    best = []
    for n in ns:
        rs = [cmath.rect(1, (cmath.phase(w) + 2 * cmath.pi * k) / n) for k in range(n)]
        best.append(max(abs((a.conjugate() * b).imag) / 2 for a in rs for b in rs))
    top = max(best)
    good = [i + 1 for i, b in enumerate(best) if abs(b - top) < 1e-12]
    return good[0] if len(good) == 1 else tuple(good)
