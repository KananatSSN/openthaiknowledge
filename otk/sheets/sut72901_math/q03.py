"""ข้อ 3 — การแทนค่าสำหรับ ∫ 1/√(a² − x²) dx: x = a sin z makes √(a² − x²) = a cos z (option 3). The options are
tan z, tan⁻¹ z, sin z, sin⁻¹ z, sec z. The answer is the tuple of options that turn a² − x² into a perfect square
of a trigonometric function. ``solve`` uses 1 − sin² = cos²; ``check`` samples z.
"""

import math

PARAMS = {"a": 1.0}
ANSWER = (3,)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
SUBS = {1: math.tan, 2: math.atan, 3: math.sin, 4: math.asin, 5: lambda z: 1 / math.cos(z)}
IDENTITY = {3: "cos"}  # 1 − sin² = cos²; 1 − tan², 1 − sec² = −tan² and the inverse functions give no square


def solve(a=1.0):
    return tuple(IDENTITY)


def check(a=1.0):
    zs = (0.2, 0.5, 0.8)
    out = []
    for k, sub in SUBS.items():
        vals = [a * a - (a * sub(z)) ** 2 for z in zs]
        if all(abs(v - (a * math.cos(z)) ** 2) < 1e-12 or abs(v - (a * math.sin(z)) ** 2) < 1e-12 for v, z in zip(vals, zs)):
            out.append(k)
    return tuple(out)
