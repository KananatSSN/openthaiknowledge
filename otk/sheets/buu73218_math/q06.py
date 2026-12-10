"""ข้อ 6 — lim_{x→a⁻} −2x/(x − a)² (a = 2): the numerator tends to −2a < 0 and the denominator to 0⁺, so −∞.

The answer is "-inf". ``check`` evaluates at a − 10⁻⁴, a − 10⁻⁶ and sees the values fall like 1/h².
"""

PARAMS = {"a": 2.0}
ANSWER = "-inf"
VARIANTS = [{"a": 1.0}, {"a": -3.0}, {"a": 5.0}]


def solve(a=2.0):
    return "-inf" if -2 * a < 0 else "inf"


def check(a=2.0):
    v1, v2 = (-2 * (a - h) / h ** 2 for h in (1e-4, 1e-6))
    if abs(v2 / v1 - 1e4) < 1e2:
        return "-inf" if v2 < 0 else "inf"
    return None
