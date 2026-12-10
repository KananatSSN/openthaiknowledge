"""A model of the graph in ข้อ 5–8, built from the transcript's description:

- x < −4: L e^{x+4}, rising from the x-axis (y → 0 as x → −∞) to an open dot (−4, L) (L = 1);
- −4 ≤ x < 0: −4 − 8/x, from the filled dot (−4, −2) through (−2, 0) up to +∞ at x = 0⁻;
- 0 < x ≤ 1: 1 + ln x, from −∞ at 0⁺ up to the filled dot (1, 1);
- 1 < x < 4: from the open dot (1, 3) down to the open dot (4, 1): 3 − 2(x − 1)/3;
- f(4) = P (P = 2); x > 4: 1 + 4(x − 4) − (x − 4)², rising to a peak and falling to −∞.

``limits`` reads the limits off the formulas; ``limits_numeric`` evaluates the model.
"""

import math

from otk.sheets.buu73212_math._lim import at_infinity


def f(x, left=1.0, point=2.0):
    if x < -4:
        return left * math.exp(x + 4)
    if x < 0:
        return -4 - 8 / x
    if x <= 1:
        return 1 + math.log(x)
    if x < 4:
        return 3 - 2 * (x - 1) / 3
    if x == 4:
        return point
    return 1 + 4 * (x - 4) - (x - 4) ** 2


def limits(left=1.0, point=2.0):
    """(lim_{4}, lim_{∞}, lim_{−∞}, lim_{−4})."""
    return (1.0, "-inf", 0.0, -2.0 if left == -2.0 else "DNE")


def limits_numeric(left=1.0, point=2.0):
    def g(x):
        return f(x, left, point)

    h = 1e-9
    at4 = (g(4 - h) + g(4 + h)) / 2 if abs(g(4 - h) - g(4 + h)) < 1e-6 else "DNE"
    lm, rm = g(-4 - h), g(-4 + h)
    at_m4 = (lm + rm) / 2 if abs(lm - rm) < 1e-6 else "DNE"
    return (at4, at_infinity(g, 1), g(-60.0), at_m4)
