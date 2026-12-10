"""ข้อ 10 — lim_{x→∞} x^{a/x} (a = 3): ln of it is a ln x/x → 0 (L'Hôpital: a/x → 0), so the limit is e⁰ = 1.

The answer is 1. ``check`` evaluates x^{a/x} at x = 10¹⁴ (within 10⁻¹¹ of the limit for |a| ≤ 10).
"""


PARAMS = {"a": 3.0}
ANSWER = 1.0
VARIANTS = [{"a": 10.0}, {"a": -2.0}, {"a": 0.5}]
TOL = 1e-9


def solve(a=3.0):
    return 1.0  # e^{lim a ln x / x} = e⁰ for every a


def check(a=3.0):
    return 1e14 ** (a / 1e14)
