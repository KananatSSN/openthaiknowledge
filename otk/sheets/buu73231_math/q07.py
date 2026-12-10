"""ข้อ 7 — f(x) = 1 − 4x³ − 3x⁴: f′ = −12x²(x + 1), f″ = −12x(3x + 2); ภาพร่างกราฟ.

The answer is (relative maxima, relative minima, inflection points) (buu73230 ``_poly``).
"""

from otk.sheets.buu73230_math._poly import analysis, analysis_numeric

PARAMS = {"c": (-3.0, -4.0, 0.0, 0.0, 1.0)}
ANSWER = (((2.0, -1.0),), (), ((-2 / 3, 43 / 27), (0.0, 1.0)))
VARIANTS = [{"c": (1.0, -4.0, 0.0, 0.0, 8.0)}, {"c": (-1.0, 0.0, 2.0, 0.0, 0.0)}, {"c": (3.0, 4.0, -12.0, 0.0, 5.0)}]
TOL = 1e-5
NOTE = "A sketch, with no printed answer; recorded as the extrema and the inflection points."


def solve(c=(-3.0, -4.0, 0.0, 0.0, 1.0)):
    r = analysis(c)
    return (r[3], r[4], r[7])


def check(c=(-3.0, -4.0, 0.0, 0.0, 1.0)):
    r = analysis_numeric(c)
    return (r[3], r[4], r[7])
