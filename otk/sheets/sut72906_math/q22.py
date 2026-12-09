"""ข้อ 22 — เส้นตรงผ่าน (−3, 1, 5) ขนานกับ x = 5 − t/√2, y = 2 + 3√2t, z = 7 + 2√2t (ทิศ ∝ ⟨−1, 6, 4⟩): option 2. The answer is the tuple of options describing the same line.

``solve`` clears the √2 by dividing by |first component| (⟨−1, 6, 4⟩) and tests parallel directions and a connecting vector by cross products; ``check`` puts two points of each option
on the target line by least squares.
"""

import math  # noqa: F401

from otk.sheets.sut72901_math._lines import matching

OPTIONS = {1: ((-3, 1, 5), (-1, 3, 2)), 2: ((-3, 1, 5), (-1, 6, 4)), 3: ((-3, 1, 5), (-1, 12, 8)), 4: ((3, -1, -5), (-1, 3, 2)),
           5: ((3, -1, -5), (-1, 6, 4))}
PARAMS = {"point": (-3.0, 1.0, 5.0), "direction": (-1 / math.sqrt(2), 3 * math.sqrt(2), 2 * math.sqrt(2))}
ANSWER = (2,)
VARIANTS = [{"direction": (-1.0, 3.0, 2.0)}, {"point": (3.0, -1.0, -5.0)}, {"direction": (-1.0, 12.0, 8.0)}]


def solve(point=(-3.0, 1.0, 5.0), direction=(-1 / math.sqrt(2), 3 * math.sqrt(2), 2 * math.sqrt(2))):
    return matching(OPTIONS, point, tuple(round(c / abs(direction[0]), 12) for c in direction))


def check(point=(-3.0, 1.0, 5.0), direction=(-1 / math.sqrt(2), 3 * math.sqrt(2), 2 * math.sqrt(2))):
    return matching(OPTIONS, point, direction, numeric=True)
