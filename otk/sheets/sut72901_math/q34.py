"""ข้อ 34 — ระนาบผ่าน P₁(5, 2, 0), P₂(1, 3, 2), P₃(3, −1, 6): normal ⟨12, 20, 14⟩ ∥ ⟨6, 10, 7⟩, 6x + 10y + 7z = 50 (option 1).

The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401

from ._planes import same, through

OPTIONS = {1: ((6, 10, 7), 50), 2: ((6, 10, 7), -50), 3: ((6, 10, 7), 100), 4: ((6, 10, 7), -100), 5: ((12, 20, 14), 50)}
PARAMS = {"p1": (5.0, 2.0, 0.0), "p2": (1.0, 3.0, 2.0), "p3": (3.0, -1.0, 6.0)}
ANSWER = (1,)
VARIANTS = [{"p1": (10.0, -3.0, 0.0)}, {"p3": (0.0, 0.0, 0.0)}, {"p1": (-5.0, -2.0, 0.0), "p2": (-1.0, -3.0, -2.0), "p3": (-3.0, 1.0, -6.0)}]


def solve(p1=(5.0, 2.0, 0.0), p2=(1.0, 3.0, 2.0), p3=(3.0, -1.0, 6.0)):
    normal, rhs = (cross(sub(p2, p1), sub(p3, p1)), dot(cross(sub(p2, p1), sub(p3, p1)), p1))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(p1=(5.0, 2.0, 0.0), p2=(1.0, 3.0, 2.0), p3=(3.0, -1.0, 6.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [p1, p2, p3]))
