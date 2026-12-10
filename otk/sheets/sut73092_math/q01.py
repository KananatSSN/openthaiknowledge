"""ข้อ 1 — จุดวิกฤตของ f(x, y) = x eˣ + y + sin y: f_x = (1 + x)eˣ = 0 and f_y = 1 + cos y = 0.

So x = −1 and y = (2k + 1)π. Of the printed options (−1, 7π), (−1, π/2), (0, 0), (1, π/2), (1, 7π)
only option 1 qualifies. The answer is the tuple of option numbers that are critical: (1,).
``check`` tests the gradient by finite differences.
"""

import math

from ._crit import grad

OPTIONS = {1: (-1.0, 7 * math.pi), 2: (-1.0, math.pi / 2), 3: (0.0, 0.0), 4: (1.0, math.pi / 2), 5: (1.0, 7 * math.pi),
           6: (-1.0, -math.pi), 7: (-1.0, 2 * math.pi)}
PARAMS = {"options": (1, 2, 3, 4, 5)}
ANSWER = (1,)
VARIANTS = [{"options": (2, 6, 7)}, {"options": (1, 6)}, {"options": (3, 4, 5, 7)}]


def solve(options=(1, 2, 3, 4, 5)):
    out = []
    for o in options:
        x, y = OPTIONS[o]
        if x == -1 and abs(math.cos(y) + 1) < 1e-12:
            out.append(o)
    return tuple(out)


def check(options=(1, 2, 3, 4, 5)):
    def f(x, y):
        return x * math.exp(x) + y + math.sin(y)

    return tuple(o for o in options if max(abs(g) for g in grad(f, *OPTIONS[o])) < 1e-6)
