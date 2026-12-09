"""ข้อ 24 — f(x) = x³ − 3x + c (c = 5): f′ = 3(x − 1)(x + 1); ช่วงเพิ่ม/ลด.

The answer is (increasing intervals, decreasing intervals) (buu73213 ``_crit``).
"""

from otk.sheets.buu73213_math._crit import analysis, analysis_numeric

PARAMS = {"c": (1.0, 0.0, -3.0, 5.0)}
ANSWER = ((("-inf", -1.0), (1.0, "inf")), ((-1.0, 1.0),))
VARIANTS = [{"c": (1.0, 0.0, -12.0, 0.0)}, {"c": (-1.0, 0.0, 3.0, 2.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}]
TOL = 1e-6


def solve(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis(c)
    return (r[1], r[2])


def check(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis_numeric(c)
    return (r[1], r[2])
