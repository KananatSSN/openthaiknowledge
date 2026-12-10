"""ข้อ 31 — ระนาบผ่าน P₁(2, 4, 3), P₂(4, 5, 3), P₃(−2, 5, 7): normal ⟨4, −8, 6⟩, 4x − 8y + 6z + 6 = 0 (option 3).

The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401
from otk.sheets.sut72901_math._planes import same, through

OPTIONS = {1: ((-4, 8, -6), -10), 2: ((-4, 8, -6), -6), 3: ((4, -8, 6), -6), 4: ((4, -8, 6), -8), 5: ((4, -8, 6), 8)}
PARAMS = {"p1": (2.0, 4.0, 3.0), "p2": (4.0, 5.0, 3.0), "p3": (-2.0, 5.0, 7.0)}
ANSWER = (3,)
VARIANTS = [{"p1": (1.0, 0.0, 0.0)}, {"p3": (0.0, 0.0, 0.0)}, {"p1": (-2.0, -4.0, -3.0), "p2": (-4.0, -5.0, -3.0), "p3": (2.0, -5.0, -7.0)}]


def solve(p1=(2.0, 4.0, 3.0), p2=(4.0, 5.0, 3.0), p3=(-2.0, 5.0, 7.0)):
    normal, rhs = (cross(sub(p2, p1), sub(p3, p1)), dot(cross(sub(p2, p1), sub(p3, p1)), p1))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(p1=(2.0, 4.0, 3.0), p2=(4.0, 5.0, 3.0), p3=(-2.0, 5.0, 7.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [p1, p2, p3]))
