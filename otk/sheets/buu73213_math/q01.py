"""ข้อ 1 — f(x) = −2x³ + 3x² + 4: f′ = −6x(x − 1); จุดวิกฤต.

The answer is the critical points (f′ = 0) (``_crit``).
"""

from ._crit import analysis, analysis_numeric

PARAMS = {"c": (-2.0, 3.0, 0.0, 4.0)}
ANSWER = (0.0, 1.0)
VARIANTS = [{"c": (1.0, -3.0, 0.0, 1.0)}, {"c": (0.0, -1.0, 4.0, 0.0)}, {"c": (2.0, 3.0, -12.0, 5.0)}]
TOL = 1e-6


def solve(c=(-2.0, 3.0, 0.0, 4.0)):
    r = analysis(c)
    return r[0]


def check(c=(-2.0, 3.0, 0.0, 4.0)):
    r = analysis_numeric(c)
    return r[0]
