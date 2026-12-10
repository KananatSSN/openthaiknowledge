"""ข้อ 6 — with A at the origin, D = (2/3)AB, E = AB + (2/3)BC, F = AC − (2/3)AC: FG = G − F = ½AB, which option 3,
(5/6)AB + (1/3)BC + (1/3)CA, equals because AB + BC + CA = 0.

The answer is FG as (coefficient of AB, coefficient of BC). ``t`` is AD/AB (= BE/BC = CF/CA) and ``g`` is DG/DE. ``solve`` works in
the basis AB, AC exactly; ``check`` uses coordinates of an equilateral triangle and solves for the coefficients."""

from fractions import Fraction

PARAMS = {'t': (2, 3), 'g': (1, 2)}
ANSWER = (0.5, 0.0)
VARIANTS = [{'t': (1, 2)}, {'g': (1, 3)}, {'t': (1, 3), 'g': (3, 4)}]
TOL = 1e-9


def solve(t=(2, 3), g=(1, 2)):
    t, g = Fraction(*t), Fraction(*g)
    # vectors as (AB, AC) coefficients
    D = (t, Fraction(0))
    E = (1 - t, t)
    Fp = (Fraction(0), 1 - t)
    G = (D[0] + g * (E[0] - D[0]), D[1] + g * (E[1] - D[1]))
    fg = (G[0] - Fp[0], G[1] - Fp[1])
    # x AB + y AC = (x + y) AB + y BC
    return (float(fg[0] + fg[1]), float(fg[1]))


def check(t=(2, 3), g=(1, 2)):
    import math
    import numpy as np
    t, g = t[0] / t[1], g[0] / g[1]
    A, B, C = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3) / 2])
    D, E, Fp = A + t * (B - A), B + t * (C - B), C + t * (A - C)
    G = D + g * (E - D)
    x, y = np.linalg.solve(np.column_stack([B - A, C - B]), G - Fp)
    return (round(float(x), 12) + 0.0, round(float(y), 12) + 0.0)
