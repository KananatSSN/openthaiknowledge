"""ข้อ 14 — (x²)³ = 64 gives x = ±2, y³ = −1/27 gives y = −1/3, z⁴ = 0.0625 gives z = ±1/2; the least x + y − z is −2 − 1/3 − 1/2 = −17/6.

The answer is the least value. ``solve`` takes the real roots by formula; ``check`` searches a grid of sixths for the roots.
"""

from fractions import Fraction

PARAMS = {"X": 64, "Y": Fraction(-1, 27), "Z": Fraction(1, 16)}
ANSWER = -17 / 6
VARIANTS = [{"X": 1}, {"Y": Fraction(8, 27)}, {"Z": Fraction(81, 16)}]
TOL = 1e-12


def _root(v, k):
    r = abs(float(v)) ** (1 / k)
    return Fraction(r).limit_denominator(1000) * (-1 if v < 0 else 1)


def solve(X=64, Y=Fraction(-1, 27), Z=Fraction(1, 16)):
    x, y, z = _root(X, 6), _root(Y, 3), _root(Z, 4)
    return float(-x + y - z)


def check(X=64, Y=Fraction(-1, 27), Z=Fraction(1, 16)):
    grid = [Fraction(k, 6) for k in range(-60, 61)]
    xs = [g for g in grid if g ** 6 == X]
    ys = [g for g in grid if g ** 3 == Y]
    zs = [g for g in grid if g ** 4 == Z]
    return float(min(x + y - z for x in xs for y in ys for z in zs))
