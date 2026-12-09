"""ข้อ 26 — เส้นตรงผ่าน (3, −1, 2) ขนานกับ x = √2 − 5t, y = π + 2t, z = e − 7t (ทิศ ⟨−5, 2, −7⟩): option 5. The answer is the tuple of options describing the same line.

``solve`` tests parallel directions and a connecting vector by cross products; ``check`` puts two points of each option
on the target line by least squares.
"""

from ._lines import matching

OPTIONS = {1: ((3, 1, 2), (-5, -2, 7)), 2: ((3, 1, 2), (5, -2, -7)), 3: ((3, 1, 2), (5, -2, 7)), 4: ((-3, -1, -2), (-5, 2, -7)),
           5: ((3, -1, 2), (-5, 2, -7))}
PARAMS = {"point": (3.0, -1.0, 2.0), "direction": (-5.0, 2.0, -7.0)}
ANSWER = (5,)
VARIANTS = [{"point": (-2.0, 1.0, -5.0)}, {"direction": (5.0, -2.0, -7.0)}, {"point": (3.0, 1.0, 2.0), "direction": (5.0, -2.0, 7.0)}]


def solve(point=(3.0, -1.0, 2.0), direction=(-5.0, 2.0, -7.0)):
    return matching(OPTIONS, point, direction)


def check(point=(3.0, -1.0, 2.0), direction=(-5.0, 2.0, -7.0)):
    return matching(OPTIONS, point, direction, numeric=True)
