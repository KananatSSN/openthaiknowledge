"""ข้อ 8 — lim_{x→a} 1/(x − a) (a = 1): −∞ from the left, +∞ from the right, so ไม่มีลิมิต.

The answer is ("DNE", −1, 1). ``check`` evaluates at a ∓ 10⁻⁶, a ∓ 10⁻⁸ (as buu73218 ข้อ 4).
"""

PARAMS = {"a": 1.0}
ANSWER = ("DNE", -1, 1)
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 4.0}]


def solve(a=1.0):
    return ("DNE", -1, 1)


def check(a=1.0):
    def f(x):
        return 1 / (x - a)

    left = [f(a - h) for h in (1e-6, 1e-8)]
    right = [f(a + h) for h in (1e-6, 1e-8)]
    sl = (1 if left[1] > 0 else -1) if abs(left[1]) > 10 * abs(left[0]) else 0
    sr = (1 if right[1] > 0 else -1) if abs(right[1]) > 10 * abs(right[0]) else 0
    return ("DNE" if sl != sr else "exists", sl, sr)
