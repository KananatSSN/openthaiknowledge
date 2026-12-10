"""ข้อ 13 — y⁽⁴⁾ + 18y″ + 81 = 0 as printed: r⁴ + 18r² = r²(r² + 18) gives y_c = c₁ + c₂x + c₃cos 3√2x + c₄sin 3√2x, and
y_p = −(81/36)x² = −(9/4)x², so y = c₁ + c₂x + c₃cos(3√2 x) + c₄sin(3√2 x) − (9/4)x².

The answer is (ω, the coefficient of x² in y_p) = (3√2, −9/4). ``check`` takes ω from numpy's roots of r⁴ + 18r² and the
x² coefficient from an RK4 solution (zero data) fitted on {1, x, x², cos ωx, sin ωx}.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"b": 18.0, "k": 81.0}
ANSWER = (3 * math.sqrt(2), -2.25)
VARIANTS = [{"b": 9.0}, {"k": 18.0}, {"b": 4.0, "k": -8.0}]
TOL = 1e-6
NOTE = ("The paper prints no answer. As printed the equation has the constant term 81 (not 81y), and the recorded "
        "answer solves it as printed; with 81y it would be (r² + 9)² = 0 and y = (c₁ + c₂x)cos 3x + (c₃ + c₄x)sin 3x.")


def solve(b=18.0, k=81.0):
    return (math.sqrt(b), -k / (2 * b))


def check(b=18.0, k=81.0):
    w = max(float(z.imag) for z in np.roots([1.0, 0.0, b, 0.0, 0.0]))
    xs = sample(0.0, 1.0, 14)
    ys = trajectory(lambda x, s: [s[1], s[2], s[3], -b * s[2] - k], 0.0, [0.0, 0.0, 0.0, 0.0], xs)
    basis = [lambda x: 1.0, lambda x: x, lambda x: x * x, lambda x: math.cos(w * x), lambda x: math.sin(w * x)]
    return (w, project(xs, ys, basis)[2])
