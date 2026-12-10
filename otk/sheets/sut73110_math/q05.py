"""ข้อ 5 — θ₁ + θ₂ ของบริเวณในจตุภาคที่ 3 ระหว่าง y = √3x, y = x/√3 และวงกลม r = r₁, r₂ (r₁² = 4/3, r₂² = 16/3).

In the third quadrant the lines are θ = π + π/6 and θ = π + π/3, so θ₁ + θ₂ = 2π + π/2 = 15π/6.
Parameterised by the two line slopes m₁ = 1/√3, m₂ = √3. ``check`` samples points of the region
and adds the extreme angles (rounded to multiples of π/12).
"""

import math

PARAMS = {"m1": 1 / math.sqrt(3), "m2": math.sqrt(3)}
ANSWER = 15 * math.pi / 6
VARIANTS = [{"m1": 1.0}, {"m2": 1.0}, {"m1": 0.0}]
TOL = 1e-9


def solve(m1=1 / math.sqrt(3), m2=math.sqrt(3)):
    return 2 * math.pi + math.atan(m1) + math.atan(m2)


def check(m1=1 / math.sqrt(3), m2=math.sqrt(3)):
    angles = []
    n = 300
    for i in range(1, n):
        for j in range(1, n):
            x, y = -2.4 * i / n, -2.4 * j / n
            r2 = x * x + y * y
            if 4 / 3 <= r2 <= 16 / 3 and min(m1, m2) * x >= y >= max(m1, m2) * x:
                angles.append(math.atan2(y, x) + 2 * math.pi)
    snap = lambda v: round(v / (math.pi / 12)) * math.pi / 12  # noqa: E731
    return snap(min(angles)) + snap(max(angles))
