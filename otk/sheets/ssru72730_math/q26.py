"""ข้อ 9 (digest 26) — r(t) = ⟨cos t², sin t², t²⟩ at t = √(π/3): r′ = 2t⟨−sin t², cos t², 1⟩, so T = ⟨−sin u, cos u, 1⟩/√2 with u = π/3:
⟨−√6/4, √2/4, √2/2⟩; T′ is along ⟨−cos u, −sin u, 0⟩, so N = ⟨−1/2, −√3/2, 0⟩; B = T × N = ⟨√6/4, −√2/4, √2/2⟩.

The answer is (T, N, B). ``check`` differences r and T numerically, normalizes, and takes the cross product with numpy.
"""

import math

import numpy as np

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"u": math.pi / 3}
ANSWER = ((-math.sqrt(6) / 4, math.sqrt(2) / 4, math.sqrt(2) / 2), (-0.5, -math.sqrt(3) / 2, 0.0), (math.sqrt(6) / 4, -math.sqrt(2) / 4, math.sqrt(2) / 2))
VARIANTS = [{"u": 1.0}, {"u": 2.0}, {"u": math.pi / 6}]
TOL = 1e-6


def solve(u=math.pi / 3):
    s = math.sqrt(2)
    T = (-math.sin(u) / s, math.cos(u) / s, 1 / s)
    N = (-math.cos(u), -math.sin(u), 0.0)
    B = (T[1] * N[2] - T[2] * N[1], T[2] * N[0] - T[0] * N[2], T[0] * N[1] - T[1] * N[0])
    return (T, N, B)


def check(u=math.pi / 3):
    t0 = math.sqrt(u)
    comps = (lambda t: math.cos(t * t), lambda t: math.sin(t * t), lambda t: t * t)

    def T(t):
        v = np.array([deriv(f, t, 1e-4) for f in comps])
        return v / np.linalg.norm(v)

    dT = np.array([deriv(lambda t, i=i: float(T(t)[i]), t0, 1e-3) for i in range(3)])
    Tv, Nv = T(t0), dT / np.linalg.norm(dT)
    Bv = np.cross(Tv, Nv)
    return tuple(tuple(float(x) for x in v) for v in (Tv, Nv, Bv))
