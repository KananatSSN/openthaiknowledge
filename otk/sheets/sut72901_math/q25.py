"""ข้อ 25 — เส้นตรงผ่าน (3, 1, −2) ขนาน ⟨2, 1, 3⟩: option 3. The answer is the tuple of options describing the same line.

``solve`` tests parallel directions and a connecting vector by cross products; ``check`` puts two points of each option
on the target line by least squares.
"""

from ._lines import matching

OPTIONS = {1: ((3, 1, -2), (2, -1, 3)), 2: ((2, -1, 3), (3, 1, -2)), 3: ((3, 1, -2), (2, 1, 3)), 4: ((2, -1, 3), (3, -1, -2)),
           5: ((3, 1, -2), (-2, 1, 3))}
PARAMS = {"point": (3.0, 1.0, -2.0), "direction": (2.0, 1.0, 3.0)}
ANSWER = (3,)
VARIANTS = [{"point": (5.0, 2.0, 1.0)}, {"direction": (2.0, -1.0, 3.0)}, {"point": (2.0, -1.0, 3.0), "direction": (3.0, 1.0, -2.0)}]


def solve(point=(3.0, 1.0, -2.0), direction=(2.0, 1.0, 3.0)):
    return matching(OPTIONS, point, direction)


def check(point=(3.0, 1.0, -2.0), direction=(2.0, 1.0, 3.0)):
    return matching(OPTIONS, point, direction, numeric=True)
