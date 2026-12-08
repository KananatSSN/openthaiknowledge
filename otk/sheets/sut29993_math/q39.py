"""ข้อ 39 — เกาส์-ไซเดล 2 รอบสำหรับ 8x − y = b₁, −x + 4y = b₂ (b = 10, 6) จาก (0, 0) และ ‖(S + D)⁻¹T‖∞.

Round 1: (5/4, 29/16); round 2: (189/128, 957/512); the iteration matrix has uniform norm 1/8.
The answer is (x₁, y₁, x₂, y₂, norm). ``check`` iterates in matrix form with numpy.
"""

import numpy as np

A = ((8.0, -1.0), (-1.0, 4.0))
PARAMS = {"b": (10.0, 6.0)}
ANSWER = (1.25, 29 / 16, 189 / 128, 957 / 512, 0.125)
VARIANTS = [{"b": (8.0, 0.0)}, {"b": (1.0, 1.0)}, {"b": (-4.0, 12.0)}]


def solve(b=(10.0, 6.0)):
    x = y = 0.0
    out = []
    for _ in range(2):
        x = (b[0] - A[0][1] * y) / A[0][0]
        y = (b[1] - A[1][0] * x) / A[1][1]
        out += [x, y]
    # (S + D)⁻¹T has the single non-zero column (−a₁₂/a₁₁, a₂₁a₁₂/(a₁₁a₂₂))
    c1 = -A[0][1] / A[0][0]
    c2 = A[1][0] * A[0][1] / (A[0][0] * A[1][1])
    return (*out, max(abs(c1), abs(c2)))


def check(b=(10.0, 6.0)):
    a = np.array(A)
    lower = np.tril(a)
    upper = a - lower
    g = np.linalg.solve(lower, upper)
    c = np.linalg.solve(lower, np.array(b))
    v = np.zeros(2)
    out = []
    for _ in range(2):
        v = -g @ v + c
        out += [float(v[0]), float(v[1])]
    return (*out, float(np.linalg.norm(g, np.inf)))
