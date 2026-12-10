"""ข้อ 26 — f(x) = x³ − 3x + c (c = 5): ช่วงโค้งคว่ำและโค้งหงาย: f″ = 6x.

The answer is (concave-down intervals, concave-up intervals) (``_concave``).
"""

from ._concave import concavity, concavity_numeric

PARAMS = {"c": (1.0, 0.0, -3.0, 5.0)}
ANSWER = ((("-inf", 0.0),), ((0.0, "inf"),))
VARIANTS = [{"c": (1.0, -3.0, 0.0, 4.0)}, {"c": (-1.0, 3.0, 3.0, 2.0)}, {"c": (2.0, 6.0, 0.0, -1.0)}]
TOL = 1e-6


def solve(c=(1.0, 0.0, -3.0, 5.0)):
    r = concavity(c)
    return r[:2]


def check(c=(1.0, 0.0, -3.0, 5.0)):
    r = concavity_numeric(c)
    return r[:2]
