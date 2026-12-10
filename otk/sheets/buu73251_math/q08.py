"""ข้อ 8 — xᵃ, xᵇ (a = 1, b = −3) อิสระเชิงเส้นหรือไม่: W = (b − a)x^{a+b−1} ≠ 0 for x > 0 when a ≠ b. The answer is True.

``check`` evaluates finite-difference Wronskians at several x.
"""

from ._pair import wronskian_numeric

PARAMS = {"a": 1.0, "b": -3.0}
ANSWER = True
VARIANTS = [{"b": 1.0}, {"a": 2.0}, {"a": -3.0, "b": -3.0}]


def solve(a=1.0, b=-3.0):
    return a != b


def check(a=1.0, b=-3.0):
    return any(abs(wronskian_numeric(a, b, x)) > 1e-6 for x in (0.5, 1.0, 2.0))
