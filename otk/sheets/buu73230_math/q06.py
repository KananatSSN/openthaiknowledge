"""ข้อ 6 — f(x) = x⁴ − 4x³ + 8: f′ = 4x²(x − 3), f″ = 12x(x − 2); ภาพร่างกราฟ.

The answer is (relative minima, inflection points) (``_poly``).
"""

from ._poly import analysis, analysis_numeric

PARAMS = {"c": (1.0, -4.0, 0.0, 0.0, 8.0)}
ANSWER = (((-19.0, 3.0),), ((0.0, 8.0), (2.0, -8.0)))
VARIANTS = [{"c": (1.0, 0.0, -2.0, 0.0, 1.0)}, {"c": (-1.0, 4.0, 0.0, 0.0, 0.0)}, {"c": (3.0, -4.0, 0.0, 0.0, 2.0)}]
TOL = 1e-5
NOTE = "A sketch, with no printed answer; recorded as the minimum and the inflection points."


def solve(c=(1.0, -4.0, 0.0, 0.0, 8.0)):
    r = analysis(c)
    return (r[4], r[7])


def check(c=(1.0, -4.0, 0.0, 0.0, 8.0)):
    r = analysis_numeric(c)
    return (r[4], r[7])
