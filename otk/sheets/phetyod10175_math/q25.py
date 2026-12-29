"""ข้อ 25 — f(x) = −2(x − 3)² + 6, whose integral from 0 to 1 is −38/3 + 6 = −20/3.

The printed key gives 12. ``check`` applies Simpson's rule, exact for a parabola."""
PARAMS = {'y': -2}
ANSWER = -20 / 3
VARIANTS = [{'y': -6}]


def solve(y=-2):
    a = (y - 6) / 4
    return a * ((-2) ** 3 - (-3) ** 3) / 3 + 6


def check(y=-2):
    # f(1) = y and f(5) = y by symmetry, f(3) = 6: interpolate
    def f(x):
        return y * (x - 3) * (x - 5) / 8 - 6 * (x - 1) * (x - 5) / 4 + y * (x - 1) * (x - 3) / 8
    return (f(0) + 4 * f(0.5) + f(1)) / 6
