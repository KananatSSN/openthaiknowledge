"""ข้อ 2 — f(x) = x⁴ − 4x³ + 8: f′ = 4x²(x − 3), f″ = 12x(x − 2); ช่วงเพิ่ม/ลด.

The answer is (increasing intervals, decreasing intervals); x = 0 is critical but f′ keeps its sign there (``_poly``).
"""

from ._poly import analysis, analysis_numeric

PARAMS = {"c": (1.0, -4.0, 0.0, 0.0, 8.0)}
ANSWER = (((3.0, "inf"),), (("-inf", 3.0),))
VARIANTS = [{"c": (1.0, 0.0, -2.0, 0.0, 1.0)}, {"c": (-1.0, 4.0, 0.0, 0.0, 0.0)}, {"c": (3.0, -4.0, 0.0, 0.0, 2.0)}]
TOL = 1e-5


def solve(c=(1.0, -4.0, 0.0, 0.0, 8.0)):
    r = analysis(c)
    return (r[1], r[2])


def check(c=(1.0, -4.0, 0.0, 0.0, 8.0)):
    r = analysis_numeric(c)
    return (r[1], r[2])
