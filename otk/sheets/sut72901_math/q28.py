"""ข้อ 28 — เส้นตรงผ่าน (1, 2, 3) ขนานกับแกน y: option 3. The answer is the tuple of options describing the same line.

``solve`` tests parallel directions and a connecting vector by cross products; ``check`` puts two points of each option
on the target line by least squares.
"""

from ._lines import matching

OPTIONS = {1: ((0, 0, 0), (1, 2, 3)), 2: ((1, 2, 3), (1, 0, 0)), 3: ((1, 2, 3), (0, 1, 0)), 4: ((1, 2, 3), (0, 0, 1)), 5: ((1, 2, 3), (1, 1, 1))}
PARAMS = {"point": (1.0, 2.0, 3.0), "direction": (0.0, 1.0, 0.0)}
ANSWER = (3,)
VARIANTS = [{"direction": (1.0, 0.0, 0.0)}, {"direction": (0.0, 0.0, 1.0)}, {"point": (0.0, 0.0, 0.0), "direction": (1.0, 2.0, 3.0)}]


def solve(point=(1.0, 2.0, 3.0), direction=(0.0, 1.0, 0.0)):
    return matching(OPTIONS, point, direction)


def check(point=(1.0, 2.0, 3.0), direction=(0.0, 1.0, 0.0)):
    return matching(OPTIONS, point, direction, numeric=True)
