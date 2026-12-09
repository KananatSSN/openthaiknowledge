"""ข้อ 19 — f(x) = −x³ + 12x: f′ = −3(x − 2)(x + 2), f″ = −6x; ภาพร่างกราฟ.

The answer is (relative maxima, relative minima, inflection points) (buu73230 ``_poly``).
"""

from otk.sheets.buu73230_math._poly import analysis, analysis_numeric

PARAMS = {"c": (-1.0, 0.0, 12.0, 0.0)}
ANSWER = (((16.0, 2.0),), ((-16.0, -2.0),), ((0.0, 0.0),))
VARIANTS = [{"c": (-1.0, 0.0, 3.0, 0.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}, {"c": (2.0, 3.0, -12.0, 1.0)}]
TOL = 1e-5
NOTE = "A sketch, with no printed answer; recorded as the extrema and the inflection points."


def solve(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis(c)
    return (r[3], r[4], r[7])


def check(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis_numeric(c)
    return (r[3], r[4], r[7])
