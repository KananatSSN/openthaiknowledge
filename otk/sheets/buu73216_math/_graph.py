"""A model of the graph in ข้อ 3–6, built from the transcript's description:

- −3 < x ≤ 0: 3/(x + 3) − 3, rising to +∞ along the dashed line x = −3 and passing (−2, 0) and (0, −2);
- 0 ≤ x < 2: the curve through (0, −2), (1, 0) to an open dot (2, L) (L = 3): −2 + a x + b x² with a + b = 2, 2a + 4b = L + 2;
- f(2) = P (P = −2), and for x > 2 a ray down to the right from (2, P): P − (x − 2).

``limits`` reads the one-sided limits off the formulas; ``limits_numeric`` evaluates next to each point.
"""

from otk.sheets.buu73212_math._lim import blowup


def f(x, top=3.0, point=-2.0):
    if x <= 0:
        return 3 / (x + 3) - 3
    if x < 2:
        b = (top + 2 - 4) / 2
        a = 2 - b
        return -2 + a * x + b * x * x
    if x == 2:
        return point
    return point - (x - 2)


def limits(top=3.0, point=-2.0):
    """(lim_{2⁻}, lim_{2⁺}, lim_{−3⁺}, lim_{−2⁻})."""
    return (top, point, "inf", 0.0)


def limits_numeric(top=3.0, point=-2.0):
    def g(x):
        return f(x, top, point)

    h = 1e-9
    return (g(2 - h), g(2 + h), blowup(g, -3.0, 1), g(-2 - h))
