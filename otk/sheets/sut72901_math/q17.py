"""ข้อ 17 — เวกเตอร์หนึ่งหน่วยที่ตั้งฉากกับ ⟨cos θ, sin θ, 1⟩ (θ = √3): ⟨cos θ/√2, sin θ/√2, −1/√2⟩ (option 4).

The answer is the tuple of options that are unit and perpendicular. ``solve`` reduces each dot product and length with
cos² + sin² = 1 (coefficients worked by hand); ``check`` evaluates numerically.
"""

import math

PARAMS = {"theta": math.sqrt(3)}
ANSWER = (4,)
VARIANTS = [{"theta": 0.0}, {"theta": 1.0}, {"theta": 2.5}]


def _options(t):
    c, s, r = math.cos(t), math.sin(t), math.sqrt(2)
    return {1: (s, -c, 1.0), 2: (s / 2, -c / 2, 0.0), 3: (c / r, s / r, 1 / r), 4: (c / r, s / r, -1 / r), 5: (c / 2, s / 2, -0.5)}


# option: (dot with ⟨cos, sin, 1⟩, squared length), after cos² + sin² = 1
REDUCED = {1: (1.0, 2.0), 2: (0.0, 0.25), 3: (2 / math.sqrt(2), 1.0), 4: (0.0, 1.0), 5: (0.0, 0.5)}


def solve(theta=math.sqrt(3)):
    return tuple(k for k, (d, l2) in REDUCED.items() if abs(d) < 1e-12 and abs(l2 - 1) < 1e-12)


def check(theta=math.sqrt(3)):
    w = (math.cos(theta), math.sin(theta), 1.0)
    return tuple(k for k, v in _options(theta).items()
                 if abs(sum(a * b for a, b in zip(v, w))) < 1e-12 and abs(sum(a * a for a in v) - 1) < 1e-12)
