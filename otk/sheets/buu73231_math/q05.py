"""ข้อ 5 — f(x) = 1 − 4x³ − 3x⁴: f′ = −12x²(x + 1), f″ = −12x(3x + 2); ช่วงโค้งหงาย/โค้งคว่ำ.

The answer is (concave-up intervals, concave-down intervals) (buu73230 ``_poly``).
"""

from otk.sheets.buu73230_math._poly import analysis, analysis_numeric

PARAMS = {"c": (-3.0, -4.0, 0.0, 0.0, 1.0)}
ANSWER = (((-2 / 3, 0.0),), (("-inf", -2 / 3), (0.0, "inf")))
VARIANTS = [{"c": (1.0, -4.0, 0.0, 0.0, 8.0)}, {"c": (-1.0, 0.0, 2.0, 0.0, 0.0)}, {"c": (3.0, 4.0, -12.0, 0.0, 5.0)}]
TOL = 1e-5


def solve(c=(-3.0, -4.0, 0.0, 0.0, 1.0)):
    r = analysis(c)
    return (r[5], r[6])


def check(c=(-3.0, -4.0, 0.0, 0.0, 1.0)):
    r = analysis_numeric(c)
    return (r[5], r[6])
