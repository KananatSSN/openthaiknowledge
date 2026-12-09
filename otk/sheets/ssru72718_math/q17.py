"""ข้อ 17 — f = 3x² + 8 (x < 2), x² + 8x (x ≥ 2): both pieces give 20 at x = 2, and the one-sided difference quotients tend to 6·2 = 12 and
2·2 + 8 = 12: f′(2) exists and equals 12.

The answer is ("yes", 12) or ("no", "DNE"). ``check`` takes Richardson-extrapolated one-sided difference quotients from the
definition.
"""

PARAMS = {"c": 8.0}
ANSWER = ("yes", 12.0)
VARIANTS = [{"c": 9.0}, {"c": 0.0}, {"c": 12.0}]
TOL = 1e-6


def f(x, c):
    return 3 * x * x + c if x < 2 else x * x + 8 * x


def solve(c=8.0):
    if 12 + c != 20:
        return ("no", "DNE")                      # not continuous at 2
    return ("yes", 12.0)


def check(c=8.0):
    def quotient(s, h):
        return (f(2 + s * h, c) - f(2.0, c)) / (s * h)

    right = 2 * quotient(1, 1e-5) - quotient(1, 2e-5)
    left = 2 * quotient(-1, 1e-5) - quotient(-1, 2e-5)
    if abs(right - left) < 1e-4 and abs(left) < 1e4:
        return ("yes", round((left + right) / 2, 6))
    return ("no", "DNE")
