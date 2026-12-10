"""ข้อ 22 — orthogonal trajectories of y² = ce^{kx} (k = 3): 2yy′ = kce^{kx} = ky², so y′ = ky/2; the trajectories satisfy
y′ = −2/(ky), i.e. ky dy = −2dx: (k/2)y² + 2x = K, or 3y² + 4x = K.

The answer is (a, 1) for ay² + x = K: (k/4, 1) = (3/4, 1). ``check`` takes the family's slope at each point by differencing its
member through that point, integrates the orthogonal direction by RK4 from (0, 3), and fits ay² + x = K by least squares.
"""

import math

import numpy as np

from otk.sheets._shared.calculus import trajectory
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0}
ANSWER = (0.75, 1.0)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=3.0):
    return (k / 4, 1.0)


def check(k=3.0):
    def slope(x, y):
        c = y * y * math.exp(-k * x)
        return deriv(lambda s: math.sqrt(c * math.exp(k * s)), x)

    xs = [0.05 * i for i in range(8)]
    ys = trajectory(lambda x, s: [-1 / slope(x, s[0])], 0.0, [3.0], xs, 200)
    # a y² + x = K  ⇔  a y² − K = −x
    (a, _), *_ = np.linalg.lstsq(np.array([[y * y, -1.0] for y in ys]), -np.array(xs), rcond=None)
    return (float(a), 1.0)
