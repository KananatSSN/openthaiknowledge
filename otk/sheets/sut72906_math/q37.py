"""ข้อ 37 — |r(t)| = R (R = √8) ทุก t และ r′ = 2√2(sin 2t i + cos 2t k): constant length makes r ⊥ r′, so
|r × r′| = |r||r′| = √8·2√2 = 8. ``check`` builds such an r, r = √2(−cos 2t, 0, sin 2t) + ⟨0, √(R² − 2), 0⟩,
and evaluates the cross product with numpy.
"""

import math

import numpy as np

PARAMS = {"R": math.sqrt(8)}
ANSWER = 8.0
VARIANTS = [{"R": 2.0}, {"R": 3.0}, {"R": math.sqrt(2)}]
TOL = 1e-9


def solve(R=math.sqrt(8)):
    return R * 2 * math.sqrt(2)


def check(R=math.sqrt(8)):
    t = 0.37
    r = np.array([-math.sqrt(2) * math.cos(2 * t), math.sqrt(R * R - 2), math.sqrt(2) * math.sin(2 * t)])
    rp = 2 * math.sqrt(2) * np.array([math.sin(2 * t), 0.0, math.cos(2 * t)])
    assert abs(np.linalg.norm(r) - R) < 1e-12
    return float(np.linalg.norm(np.cross(r, rp)))
