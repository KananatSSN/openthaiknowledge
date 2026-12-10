"""ข้อ 41 — ระนาบที่มี L₁: (1, 0, 2) + t⟨2, 3, −1⟩ และ L₂: (−1, 2, 8) + s⟨1, 1, −1⟩: normal d₁ × d₂ = ⟨−2, 1, −1⟩, 2x − y + z = 4 (option 2).

The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401

from ._planes import same, through

OPTIONS = {1: ((2, -1, -1), 4), 2: ((2, -1, 1), 4), 3: ((2, 1, -1), 4), 4: ((2, 1, -1), -4), 5: ((2, 1, 1), 4)}
PARAMS = {"a": (1.0, 0.0, 2.0), "d1": (2.0, 3.0, -1.0), "b": (-1.0, 2.0, 8.0), "d2": (1.0, 1.0, -1.0)}
ANSWER = (2,)
VARIANTS = [{"a": (3.0, 3.0, 1.0)}, {"b": (0.0, 3.0, 7.0)}, {"a": (2.0, 1.0, 1.0), "b": (2.0, 1.0, 1.0), "d2": (0.0, 1.0, 1.0)}]


def solve(a=(1.0, 0.0, 2.0), d1=(2.0, 3.0, -1.0), b=(-1.0, 2.0, 8.0), d2=(1.0, 1.0, -1.0)):
    normal, rhs = (cross(d1, d2), dot(cross(d1, d2), a))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(a=(1.0, 0.0, 2.0), d1=(2.0, 3.0, -1.0), b=(-1.0, 2.0, 8.0), d2=(1.0, 1.0, -1.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [a, tuple(x + y for x, y in zip(a, d1)), tuple(x + y for x, y in zip(b, d2))]))
