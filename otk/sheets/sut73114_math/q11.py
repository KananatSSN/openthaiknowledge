"""ข้อ 11 — ชนิดของ y²y′ − y³/x = a x y (a = 1), ตามรูป −(x⁻¹y³ + a xy) dx + y² dy = 0: homogeneous.

Every term has total degree 2 (homogeneous); N = y² depends on y (not linear); M_y ≠ N_x = 0 (not exact);
M is not a product f(x)g(y) (not separable). Shared closed and numeric classifiers. The closed
test reads linearity off the printed M and N; with a = 0 the equation collapses to y′ = 2y/x, which
only the numeric test would call linear, so the variants keep a ≠ 0 as on the sheet.
"""

from otk.sheets._shared.odes import classify, classify_numeric

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = ("homogeneous",)
VARIANTS = [{"a": 2.0}, {"b": 0.0}, {"a": 0.5, "b": 2.0}]


def _eq(a, b):
    return [(-b, -1, 3, "poly"), (-a, 1, 1, "poly")], [(1.0, 0, 2, "poly")]


def solve(a=1.0, b=1.0):
    return classify(*_eq(a, b))


def check(a=1.0, b=1.0):
    return classify_numeric(*_eq(a, b))
