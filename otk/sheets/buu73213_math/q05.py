"""ข้อ 5 — f(x) = 2x² − 8x: f′ = 4(x − 2); ช่วงเพิ่ม/ลด.

The answer is (increasing intervals, decreasing intervals) (``_crit``).
"""

from ._crit import analysis, analysis_numeric

PARAMS = {"c": (0.0, 2.0, -8.0, 0.0)}
ANSWER = (((2.0, "inf"),), (("-inf", 2.0),))
VARIANTS = [{"c": (1.0, -3.0, 0.0, 1.0)}, {"c": (0.0, -1.0, 4.0, 0.0)}, {"c": (2.0, 3.0, -12.0, 5.0)}]
TOL = 1e-6


def solve(c=(0.0, 2.0, -8.0, 0.0)):
    r = analysis(c)
    return (r[1], r[2])


def check(c=(0.0, 2.0, -8.0, 0.0)):
    r = analysis_numeric(c)
    return (r[1], r[2])
