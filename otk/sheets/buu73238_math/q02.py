"""ข้อ 2 — l₁: (2, 3, 4) + t(1, 1, −1), l₂: (1, 4, 5) + s(−1, 2, −1) เป็นเส้นไขว้ต่างระดับ: d₁ × d₂ = (1, 2, 3) ≠ 0 and
(P₂ − P₁)·(1, 2, 3) = 4 ≠ 0, so they are not parallel and do not meet; their distance is 4/√14.

A "show that" item; the answer records ("skew", distance). ``check`` minimizes |l₁(t) − l₂(s)| by least squares (numpy).
"""

import math

import numpy as np

PARAMS = {"p2": (1.0, 4.0, 5.0)}
P1, D1, D2 = (2.0, 3.0, 4.0), (1.0, 1.0, -1.0), (-1.0, 2.0, -1.0)
ANSWER = ("skew", 4 / math.sqrt(14))
VARIANTS = [{"p2": (0.0, 0.0, 0.0)}, {"p2": (5.0, 1.0, 2.0)}, {"p2": (3.0, 4.0, 3.0)}]
TOL = 1e-9
NOTE = "A 'show that' item; recorded as the verdict and the distance between the lines."


def solve(p2=(1.0, 4.0, 5.0)):
    n = (D1[1] * D2[2] - D1[2] * D2[1], D1[2] * D2[0] - D1[0] * D2[2], D1[0] * D2[1] - D1[1] * D2[0])
    dist = abs(sum((q - p) * c for p, q, c in zip(P1, p2, n))) / math.hypot(*n)
    return ("skew" if dist > 1e-12 else "intersect", dist)


def check(p2=(1.0, 4.0, 5.0)):
    M = np.column_stack([np.array(D1), -np.array(D2)])
    (t, s), *_ = np.linalg.lstsq(M, np.array(p2) - np.array(P1), rcond=None)
    dist = float(np.linalg.norm(np.array(P1) + t * np.array(D1) - np.array(p2) - s * np.array(D2)))
    return ("skew" if dist > 1e-9 else "intersect", dist)
