"""ข้อ 15 — f(x) = −x³ + 12x: f′ = −3(x − 2)(x + 2), f″ = −6x; ช่วงเพิ่ม/ลด.

The answer is (increasing intervals, decreasing intervals) (buu73230 ``_poly``).
"""

from otk.sheets.buu73230_math._poly import analysis, analysis_numeric

PARAMS = {"c": (-1.0, 0.0, 12.0, 0.0)}
ANSWER = (((-2.0, 2.0),), (("-inf", -2.0), (2.0, "inf")))
VARIANTS = [{"c": (-1.0, 0.0, 3.0, 0.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}, {"c": (2.0, 3.0, -12.0, 1.0)}]
TOL = 1e-5


def solve(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis(c)
    return (r[1], r[2])


def check(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis_numeric(c)
    return (r[1], r[2])
