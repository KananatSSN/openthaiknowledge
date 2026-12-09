"""ข้อ 28 — เขียนกราฟของ f(x) = x³ − 3x + 5: a cubic rising to a relative maximum (−1, 7), falling through the inflection point
(0, 5) to a relative minimum (1, 3), then rising.

A sketch with no printed answer; recorded as (relative maximum, inflection point, relative minimum) (buu73213 ``_crit``,
``_concave``).
"""

from otk.sheets.buu73213_math._crit import analysis, analysis_numeric

from ._concave import concavity, concavity_numeric

PARAMS = {"c": (1.0, 0.0, -3.0, 5.0)}
ANSWER = ((7.0, -1.0), (0.0, 5.0), (3.0, 1.0))
VARIANTS = [{"c": (1.0, 0.0, -12.0, 0.0)}, {"c": (-1.0, 0.0, 3.0, 2.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}]
TOL = 1e-6
NOTE = "A sketch, with no printed answer; recorded as the turning points and the inflection point."


def solve(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis(c)
    return (r[3][0], concavity(c)[2], r[4][0])


def check(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis_numeric(c)
    return (r[3][0], concavity_numeric(c)[2], r[4][0])
