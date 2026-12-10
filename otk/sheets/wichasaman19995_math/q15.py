"""ข้อ 15 — the foci are 6 apart, so c = 3 and the centre is (3, 0); a common point is 6 and 2 from them,
so the ellipse has 2a = 8 and the hyperbola 2a = 4: (x − 3)²/16 + y²/7 = 1 and (x − 3)²/4 − y²/5 = 1.

The answer is (a² and b² of the ellipse, a² and b² of the hyperbola). ``check`` builds the common point
and solves each standard form through it for a²."""

import math

PARAMS = {'f2': 6, 'd1': 6, 'd2': 2}
ANSWER = (16, 7, 4, 5)
VARIANTS = [{'d1': 5, 'd2': 3}, {'d1': 7, 'd2': 3}, {'f2': 8, 'd1': 7, 'd2': 5}]


def solve(f2=6, d1=6, d2=2):
    c2 = (f2 / 2) ** 2
    ae, ah = ((d1 + d2) / 2) ** 2, ((d1 - d2) / 2) ** 2
    return (ae, ae - c2, ah, c2 - ah)


def check(f2=6, d1=6, d2=2):
    px = (d1 * d1 - d2 * d2 + f2 * f2) / (2 * f2)       # the circles about the two foci
    py2 = d1 * d1 - px * px
    u, c2 = (px - f2 / 2) ** 2, (f2 / 2) ** 2
    # Ellipse u/A + py²/(A − c²) = 1 and hyperbola u/A − py²/(c² − A) = 1 both reduce to
    # A² − (u + py² + c²)A + u·c² = 0; the larger root is the ellipse's, the smaller the hyperbola's.
    s = u + py2 + c2
    root = math.sqrt(s * s - 4 * u * c2)
    ae, ah = (s + root) / 2, (s - root) / 2
    return (ae, ae - c2, ah, c2 - ah)
