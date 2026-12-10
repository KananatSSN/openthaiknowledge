"""ข้อ 25 — f(x) = x³ − 3x + c (c = 5): f′ = 3(x − 1)(x + 1); ค่าสูงสุด/ต่ำสุดสัมพัทธ์.

The answer is (relative maxima, relative minima) as (value, at) (buu73213 ``_crit``).
"""

from otk.sheets.buu73213_math._crit import analysis, analysis_numeric

PARAMS = {"c": (1.0, 0.0, -3.0, 5.0)}
ANSWER = (((7.0, -1.0),), ((3.0, 1.0),))
VARIANTS = [{"c": (1.0, 0.0, -12.0, 0.0)}, {"c": (-1.0, 0.0, 3.0, 2.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}]
TOL = 1e-6


def solve(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis(c)
    return (r[3], r[4])


def check(c=(1.0, 0.0, -3.0, 5.0)):
    r = analysis_numeric(c)
    return (r[3], r[4])
