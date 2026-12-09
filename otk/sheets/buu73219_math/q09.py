"""ข้อ 9 — lim_{x→a} 1/(x − a)² (a = 1): +∞ from both sides, so the limit is ∞.

The answer is "inf". ``check`` evaluates on both sides at h = 10⁻⁴, 10⁻⁶ and sees growth like 1/h².
"""

PARAMS = {"a": 1.0}
ANSWER = "inf"
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 4.0}]


def solve(a=1.0):
    return "inf"


def check(a=1.0):
    def f(x):
        return 1 / (x - a) ** 2

    both = all(f(a + s * 1e-6) / f(a + s * 1e-4) > 1e3 and f(a + s * 1e-6) > 0 for s in (-1, 1))
    return "inf" if both else None
