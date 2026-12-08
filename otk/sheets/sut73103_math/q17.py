"""ข้อ 17 — ฟังก์ชันใดไม่ใช่ผลเฉลยของ y″ − k²y = 0 (k = 2).

The options as coefficients on (e^{kx}, e^{−kx}, x e^{kx}): e^{2x} − e^{−2x}, e^{2x}, x e^{2x},
e^{−2x}, sinh 2x = (e^{2x} − e^{−2x})/2. Solutions are exactly those with no x e^{kx} part,
so the answer is option 3. ``check`` evaluates the residual y″ − k²y by finite differences.
"""

import math

OPTIONS = {1: (1.0, -1.0, 0.0), 2: (1.0, 0.0, 0.0), 3: (0.0, 0.0, 1.0), 4: (0.0, 1.0, 0.0), 5: (0.5, -0.5, 0.0),
           6: (2.0, 3.0, 0.0), 7: (1.0, 0.0, -2.0)}
PARAMS = {"k": 2.0, "options": (1, 2, 3, 4, 5)}
ANSWER = (3,)
VARIANTS = [{"k": 1.0}, {"options": (1, 6, 7)}, {"k": 3.0, "options": (2, 4, 5, 6)}]


def solve(k=2.0, options=(1, 2, 3, 4, 5)):
    return tuple(o for o in options if OPTIONS[o][2] != 0)


def check(k=2.0, options=(1, 2, 3, 4, 5)):
    out = []
    for o in options:
        a, b, c = OPTIONS[o]

        def y(x):
            return a * math.exp(k * x) + b * math.exp(-k * x) + c * x * math.exp(k * x)

        h = 1e-4
        res = [(y(x + h) - 2 * y(x) + y(x - h)) / h ** 2 - k * k * y(x) for x in (0.1, 0.4, 0.7)]
        if max(abs(r) for r in res) > 1e-3:
            out.append(o)
    return tuple(out)
