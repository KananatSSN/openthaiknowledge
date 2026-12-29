"""ข้อ 24 — f′ = x² + 3x + 2, f = x³/3 + 3x²/2 + 2x + 23/6, f(1) = 23/3.

``check`` adds up f′ from −1 to 1 by Simpson's rule."""
PARAMS = {'low': 3}
ANSWER = 23 / 3
VARIANTS = [{'low': 1}]


def solve(low=3):
    return low + 2 / 3 + 0 + 4                  # the integral of x² + 3x + 2


def check(low=3):
    def slope(x):                               # 0 at −1, with derivative 3 + 2x
        return (x + 1) * ((3 + 2 * -1) + (3 + 2 * x)) / 2
    return low + (slope(-1) + 4 * slope(0) + slope(1)) / 3
