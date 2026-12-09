"""ข้อ 19 — L⁻¹{e^{−4s}/s³} = (t − 4)²u₄(t)/2.

The answer is f at t = (3.0, 5.0, 6.5). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""


from otk.sheets.buu73255_math._lap import invert

PARAMS = {"c": 4.0}
TS = (3.0, 5.0, 6.5)
VARIANTS = [{"c": 1.0}, {"c": 2.0}, {"c": 6.0}]
TOL = 1e-7


def solve(c=4.0):
    return tuple((t - c) ** 2 / 2 if t > c else 0.0 for t in TS)


def check(c=4.0):
    return invert([(lambda s: 1 / s ** 3, c)], TS)[0]


ANSWER = solve()
