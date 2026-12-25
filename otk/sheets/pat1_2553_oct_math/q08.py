"""ข้อ 8 — ก: the centre (−3, 2) is 145/29 = 5 from the line but the radius is 6: wrong. ข: (y − 3)² = −16(x − 5) has the vertex (5, 3): wrong.

``k`` is the 23 and ``s`` the 16 of 16x. The answer is (ก, ข). ``check`` counts the common points and tests the focus property."""
from fractions import Fraction

PARAMS = {'k': 23, 's': 16}
ANSWER = (False, False)
VARIANTS = [{'k': 12}, {'s': -16}, {'k': 12, 's': -16}]


def solve(k, s):
    far = Fraction(abs(21 * -3 + 20 * 2 + 168), 29)
    # (y − 3)² = −s(x − 80/s): vertex 80/s, focus −s/4 further
    vertex = Fraction(80, s)
    return far ** 2 == k + 13, (vertex, vertex - Fraction(s, 4)) == (-5, -1)


def check(k, s):
    # the line is x = −8 + 20t, y = −21t
    a, b, c = 841, -320 + 120 + 84, 64 - 48 - k
    focus = all((x + 1) ** 2 + (y - 3) ** 2 == (x + 9) ** 2 for y in range(-5, 6) for x in (Fraction(71 + 6 * y - y * y, s),))
    return b * b == 4 * a * c, focus
