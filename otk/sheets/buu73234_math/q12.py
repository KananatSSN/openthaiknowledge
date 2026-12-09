"""ข้อ 12 — หมุน r = 2a sin θ (a = 1, 0 ≤ θ ≤ π) รอบแกน x: S = 2π∫₀^π y ds = 2π∫₀^π (2a sin θ)(sin θ)(2a)dθ = 4π²a².

The circle x² + (y − a)² = a² swept about the x-axis is a torus with both radii a, whose area is 4π²a². The paper asks for the
integral only; the answer records its value. ``check`` uses Pappus: (length 2πa)·(2π × centroid height a).
"""

import math

PARAMS = {"a": 1.0}
ANSWER = 4 * math.pi ** 2
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
TOL = 1e-9
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(a=1.0):
    # ∫₀^π 4a² sin²θ dθ = 2πa²; times 2π
    return 2 * math.pi * 4 * a * a * math.pi / 2


def check(a=1.0):
    return (2 * math.pi * a) * (2 * math.pi * a)
