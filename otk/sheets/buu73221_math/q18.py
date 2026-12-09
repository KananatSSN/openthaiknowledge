"""ข้อ 18 — Σ (1 + 1/n)^{k/n} (k = 2): the terms tend to 1 ≠ 0, so ลู่ออก by the nth-term test.

The answer is ("diverges", "nth-term", 1). ``check`` evaluates a far term (buu73246 ``_conv``).
"""

from otk.sheets.buu73246_math._conv import far

PARAMS = {"k": 2.0}
ANSWER = ("diverges", "nth-term", 1.0)
VARIANTS = [{"k": 1.0}, {"k": 10.0}, {"k": -3.0}]
TOL = 1e-6


def solve(k=2.0):
    return ("diverges", "nth-term", 1.0)


def check(k=2.0):
    lim = far(lambda n: (1 + 1 / n) ** (k / n))
    return ("diverges" if abs(lim) > 1e-3 else "inconclusive", "nth-term", lim)
