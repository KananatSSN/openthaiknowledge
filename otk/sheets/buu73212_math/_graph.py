"""A model of the graph in ข้อ 5–8, built from the features the transcript describes:

- x < −1: −1 + (L + 1)e^{x+1}, rising from the asymptote y = −1 to an open dot (−1, L) (L = 2);
- −1 ≤ x < 1: the line through (−1, −1) and (0, 1), y = 2x + 1, to an open dot (1, 3); f(1) = P (P = 2);
- 1 < x < 2: an arch starting from (1, 3) and falling to −∞ at the asymptote x = 2: 3 + 4(x − 1) + (x − 1)²/(x − 2);
- 2 < x ≤ 4: the line from (2, 3) through (3, 0), y = 9 − 3x.

``limits`` reads the one-sided limits off the pieces' formulas; ``limits_numeric`` evaluates the model next to each point.
"""

import math

from ._lim import blowup


def f(x, left_top=2.0, point=2.0):
    if x < -1:
        return -1 + (left_top + 1) * math.exp(x + 1)
    if x < 1:
        return 2 * x + 1
    if x == 1:
        return point
    if x < 2:
        return 3 + 4 * (x - 1) + (x - 1) ** 2 / (x - 2)
    return 9 - 3 * x


def limits(left_top=2.0, point=2.0):
    """(lim_{2⁻}, lim_{1}, lim_{−1}, lim_{−∞})."""
    at_minus1 = left_top if left_top == -1.0 else "DNE"
    return ("-inf", 3.0, at_minus1, -1.0)


def limits_numeric(left_top=2.0, point=2.0):
    def g(x):
        return f(x, left_top, point)

    h = 1e-9
    at1 = (g(1 - h) + g(1 + h)) / 2 if abs(g(1 - h) - g(1 + h)) < 1e-6 else "DNE"
    lm, rm = g(-1 - h), g(-1 + h)
    at_minus1 = (lm + rm) / 2 if abs(lm - rm) < 1e-6 else "DNE"
    return (blowup(g, 2.0, -1), at1, at_minus1, g(-60.0))
