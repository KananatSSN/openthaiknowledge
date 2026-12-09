"""ข้อ 28 — ระนาบผ่าน (2, 1, −3) ตั้งฉากกับเส้นตรงทิศ ⟨5, −3, 1⟩: 5x − 3y + z = 4 (option 1).

The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401
from otk.sheets.sut72901_math._planes import same, through

OPTIONS = {1: ((5, -3, 1), 4), 2: ((5, -3, 1), -4), 3: ((5, -3, 1), 0), 4: ((2, 1, -3), 7), 5: ((2, 1, -3), -7)}
PARAMS = {"p": (2.0, 1.0, -3.0), "d": (5.0, -3.0, 1.0)}
ANSWER = (1,)
VARIANTS = [{"p": (0.0, 0.0, 0.0)}, {"d": (2.0, 1.0, -3.0)}, {"p": (1.0, 1.0, 2.0), "d": (2.0, 1.0, -3.0)}]


def solve(p=(2.0, 1.0, -3.0), d=(5.0, -3.0, 1.0)):
    normal, rhs = (d, dot(d, p))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(p=(2.0, 1.0, -3.0), d=(5.0, -3.0, 1.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [tuple(float(v) for v in np.array(p) + w) for w in [np.zeros(3), *np.linalg.svd(np.array([d]))[2][1:]]]))
