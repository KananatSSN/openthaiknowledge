"""ข้อ 6 — at −1⁺ the numerator x² + 2 → 3, x → −1 and x + 1 → 0⁺, so the quotient → 3/(0⁻) = −∞.

The answer is "-inf" or "inf" for (x² + c)/((x + 1)x). ``check`` evaluates just right of −1."""

PARAMS = {'c': 2.0}
ANSWER = "-inf"
VARIANTS = [{'c': -2.0}, {'c': -0.5}, {'c': -5.0}]


def solve(c=2.0):
    return "-inf" if (1 + c) / -1 < 0 else "inf"


def check(c=2.0):
    x = -1 + 1e-9
    v = (x * x + c) / ((x + 1) * x)
    assert abs(v) > 1e6
    return "-inf" if v < 0 else "inf"
