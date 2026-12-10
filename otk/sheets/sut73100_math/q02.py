"""ข้อ 2 — ทรงกลมรัศมี R = 3 cm เจาะรูผ่านแนวกลางด้วยดอกสว่านเส้นผ่านศูนย์กลาง 2 cm (r = 1).

The remaining solid (cylindrical shells r ≤ ρ ≤ R, height 2√(R² − ρ²)) has volume
(4π/3)(R² − r²)^{3/2} = 64√2π/3 cm³.

``check`` integrates in the other direction: washers along the axis, from
z = −h to h with h = √(R² − r²), each of area π((R² − z²) − r²).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 3.0, "r": 1.0}
ANSWER = 64 * math.sqrt(2) * math.pi / 3
VARIANTS = [{"R": 5.0, "r": 3.0}, {"R": 2.0, "r": 1.0}, {"R": 4.0, "r": 0.5}]


def solve(R=3.0, r=1.0):
    return 4 * math.pi / 3 * (R * R - r * r) ** 1.5


def check(R=3.0, r=1.0):
    h = math.sqrt(R * R - r * r)
    return gauss(lambda z: math.pi * (R * R - z * z - r * r), -h, h)
