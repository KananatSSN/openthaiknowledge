"""ข้อ 27 — ระนาบที่มี L₁: (2, 4, −2) + t⟨3, −1, −2⟩ และ L₂: (3, −1, 2) + s⟨2, −3, 1⟩: normal ∥ ⟨1, 1, 1⟩, x + y + z = 4 (option 3).

The variants move each line's point along its own line, so
the lines stay the same. The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401
from otk.sheets.sut72901_math._planes import same, through

OPTIONS = {1: ((1, 1, 1), 2), 2: ((1, -1, -1), 3), 3: ((1, 1, 1), 4), 4: ((1, -1, 1), 5), 5: ((1, 1, -1), 6)}
PARAMS = {"a": (2.0, 4.0, -2.0), "d1": (3.0, -1.0, -2.0), "b": (3.0, -1.0, 2.0), "d2": (2.0, -3.0, 1.0)}
ANSWER = (3,)
VARIANTS = [{"a": (5.0, 3.0, -4.0)}, {"b": (1.0, 2.0, 1.0)}, {"a": (-1.0, 5.0, 0.0), "b": (-1.0, 5.0, 0.0)}]


def solve(a=(2.0, 4.0, -2.0), d1=(3.0, -1.0, -2.0), b=(3.0, -1.0, 2.0), d2=(2.0, -3.0, 1.0)):
    normal, rhs = (cross(d1, d2), dot(cross(d1, d2), a))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(a=(2.0, 4.0, -2.0), d1=(3.0, -1.0, -2.0), b=(3.0, -1.0, 2.0), d2=(2.0, -3.0, 1.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [a, tuple(x + y for x, y in zip(a, d1)), tuple(x + y for x, y in zip(b, d2))]))
