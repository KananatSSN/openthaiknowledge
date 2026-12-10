"""ข้อ 31 — ระนาบผ่าน (1, 3, 2) ที่มี ⟨−3, 6, 1⟩ เป็นแนวฉาก: −3x + 6y + z = 17, i.e. 3x − 6y − z + 17 = 0 (option 5).

The answer is the tuple of options giving the same plane. ``solve`` compares (n, e) up to a factor; ``check``
substitutes three points of the target plane.
"""

import numpy as np  # noqa: F401

from otk.sheets.sut72895_math._vec import cross, dot, sub  # noqa: F401

from ._planes import same, through

OPTIONS = {1: ((3, 6, 1), -17), 2: ((3, -6, -1), 17), 3: ((3, 6, -1), -17), 4: ((3, 6, 1), 17), 5: ((3, -6, -1), -17)}
PARAMS = {"p": (1.0, 3.0, 2.0), "n": (-3.0, 6.0, 1.0)}
ANSWER = (5,)
VARIANTS = [{"p": (0.0, 0.0, 0.0)}, {"n": (3.0, 6.0, 1.0)}, {"p": (-1.0, 2.0, 5.0), "n": (3.0, 6.0, -1.0)}]


def solve(p=(1.0, 3.0, 2.0), n=(-3.0, 6.0, 1.0)):
    normal, rhs = (n, dot(n, p))
    return tuple(k for k, opt in OPTIONS.items() if same(opt, normal, rhs))


def check(p=(1.0, 3.0, 2.0), n=(-3.0, 6.0, 1.0)):
    return tuple(k for k, opt in OPTIONS.items() if through(opt, [tuple(float(v) for v in np.array(p) + w) for w in [np.zeros(3), *np.linalg.svd(np.array([n]))[2][1:]]]))
