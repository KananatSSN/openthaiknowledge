"""ข้อ 4 — lim_{x→2}(x² + x − 6)/(x² − 4x + 4) = lim (x + 3)/(x − 2): the numerator tends to 5 and the denominator to 0⁻/0⁺,
so the left limit is −∞, the right +∞, and the limit does not exist.

The answer is ("DNE", −1, 1), the signs of the one-sided infinite limits. ``check`` evaluates at 2 ∓ 10⁻⁶, 2 ∓ 10⁻⁸.
"""

PARAMS = {"b": 3.0}
ANSWER = ("DNE", -1, 1)
VARIANTS = [{"b": 1.0}, {"b": -5.0}, {"b": 10.0}]
NOTE = "The transcriber left no answer; the recorded one is derived here."


def solve(b=3.0):
    """(x − 2)(x + b)/(x − 2)²: the sign of 2 + b decides which side is +∞."""
    s = 1 if 2 + b > 0 else -1
    return ("DNE", -s, s)


def check(b=3.0):
    def f(x):
        return (x - 2) * (x + b) / (x - 2) ** 2

    left = [f(2 - h) for h in (1e-6, 1e-8)]
    right = [f(2 + h) for h in (1e-6, 1e-8)]
    sl = (1 if left[1] > 0 else -1) if abs(left[1]) > 10 * abs(left[0]) else 0
    sr = (1 if right[1] > 0 else -1) if abs(right[1]) > 10 * abs(right[0]) else 0
    return ("DNE" if sl != sr else "exists", sl, sr)
