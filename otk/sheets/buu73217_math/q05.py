"""ข้อ 5 — lim_{x→a} 1/(x² − a²) (a = 2): x² − a² → 0⁻ from the left and 0⁺ from the right, so the one-sided limits are −∞ and
+∞: the limit does not exist.

The answer is ("DNE", −1, 1): the signs of the left and right infinite limits. ``check`` evaluates at a ∓ 10⁻⁶ and a ∓ 10⁻⁸
and sees each side grow in its sign.
"""

PARAMS = {"a": 2.0}
ANSWER = ("DNE", -1, 1)
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]


def solve(a=2.0):
    return ("DNE", -1, 1)


def check(a=2.0):
    def f(x):
        return 1 / (x * x - a * a)

    left = [f(a - h) for h in (1e-6, 1e-8)]
    right = [f(a + h) for h in (1e-6, 1e-8)]
    sl = -1 if left[1] < left[0] < 0 else 0
    sr = 1 if right[1] > right[0] > 0 else 0
    return ("DNE" if sl != sr else "exists", sl, sr)
