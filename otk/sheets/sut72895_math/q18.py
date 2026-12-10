"""ข้อ 18 — พื้นที่สามเหลี่ยม P₁(2, 2, 0), P₂(−1, 0, 2), P₃(0, 4, 3): |(P₂ − P₁) × (P₃ − P₁)|/2 = |⟨−10, 5, −10⟩|/2 = 7.5. The check uses Heron's formula."""

import math  # noqa: F401

import numpy as np

from ._vec import cross, dot, scale, sub  # noqa: F401

PARAMS = {"p1": (2.0, 2.0, 0.0), "p2": (-1.0, 0.0, 2.0), "p3": (0.0, 4.0, 3.0)}
ANSWER = 7.5
VARIANTS = [{"p1": (0.0, 0.0, 0.0)}, {"p3": (1.0, 1.0, 1.0)}, {"p2": (3.0, -2.0, 5.0)}]


def _proj(a, b):
    a, b = np.array(a), np.array(b)
    return (a @ b) / (b @ b) * b


def _heron(p1, p2, p3):
    a, b, c = (float(np.linalg.norm(np.subtract(x, y))) for x, y in ((p1, p2), (p2, p3), (p3, p1)))
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))


def solve(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    return math.sqrt(dot(cross(sub(p2, p1), sub(p3, p1)), cross(sub(p2, p1), sub(p3, p1)))) / 2


def check(p1=(2.0, 2.0, 0.0), p2=(-1.0, 0.0, 2.0), p3=(0.0, 4.0, 3.0)):
    return _heron(p1, p2, p3)
