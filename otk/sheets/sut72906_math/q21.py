"""ข้อ 21 — เส้นตรงผ่าน (−3, 1, 5) ขนาน ⟨−4, −4, 2⟩: option 2. The answer is the tuple of options describing the same line.

``solve`` tests parallel directions and a connecting vector by cross products; ``check`` puts two points of each option
on the target line by least squares.
"""

import math  # noqa: F401

from otk.sheets.sut72901_math._lines import matching

OPTIONS = {1: ((4, 4, -2), (3, -1, -5)), 2: ((-3, 1, 5), (4, 4, -2)), 3: ((4, 4, -2), (-3, -1, 5)), 4: ((-3, 1, 5), (-4, -4, -2)),
           5: ((-4, -4, 2), (-3, 1, 5))}
PARAMS = {"point": (-3.0, 1.0, 5.0), "direction": (-4.0, -4.0, 2.0)}
ANSWER = (2,)
VARIANTS = [{"point": (1.0, 5.0, 3.0)}, {"direction": (3.0, -1.0, -5.0)}, {"point": (4.0, 4.0, -2.0), "direction": (-3.0, -1.0, 5.0)}]


def solve(point=(-3.0, 1.0, 5.0), direction=(-4.0, -4.0, 2.0)):
    return matching(OPTIONS, point, direction)


def check(point=(-3.0, 1.0, 5.0), direction=(-4.0, -4.0, 2.0)):
    return matching(OPTIONS, point, direction, numeric=True)
