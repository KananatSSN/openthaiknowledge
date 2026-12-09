"""ข้อ 2 — f(x) = −2x³ + 3x² + 4: f′ = −6x(x − 1); ช่วงเพิ่ม/ลด.

The answer is (increasing intervals, decreasing intervals) (``_crit``).
"""

from ._crit import analysis, analysis_numeric

PARAMS = {"c": (-2.0, 3.0, 0.0, 4.0)}
ANSWER = (((0.0, 1.0),), (("-inf", 0.0), (1.0, "inf")))
VARIANTS = [{"c": (1.0, -3.0, 0.0, 1.0)}, {"c": (0.0, -1.0, 4.0, 0.0)}, {"c": (2.0, 3.0, -12.0, 5.0)}]
TOL = 1e-6


def solve(c=(-2.0, 3.0, 0.0, 4.0)):
    r = analysis(c)
    return (r[1], r[2])


def check(c=(-2.0, 3.0, 0.0, 4.0)):
    r = analysis_numeric(c)
    return (r[1], r[2])
