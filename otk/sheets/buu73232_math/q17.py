"""ข้อ 17 — f(x) = −x³ + 12x: f′ = −3(x − 2)(x + 2), f″ = −6x; จุดสูงสุด/ต่ำสุดสัมพัทธ์ (max (2, 16), min (−2, −16)).

The answer is (relative maxima, relative minima) as (value, at) (buu73230 ``_poly``).
"""

from otk.sheets.buu73230_math._poly import analysis, analysis_numeric

PARAMS = {"c": (-1.0, 0.0, 12.0, 0.0)}
ANSWER = (((16.0, 2.0),), ((-16.0, -2.0),))
VARIANTS = [{"c": (-1.0, 0.0, 3.0, 0.0)}, {"c": (1.0, -3.0, 0.0, 4.0)}, {"c": (2.0, 3.0, -12.0, 1.0)}]
TOL = 1e-5


def solve(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis(c)
    return (r[3], r[4])


def check(c=(-1.0, 0.0, 12.0, 0.0)):
    r = analysis_numeric(c)
    return (r[3], r[4])
