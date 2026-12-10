"""ข้อ 6 — y″ + y′ = 2x + 5, y(0) = 3, y′(0) = 2 ด้วยการแปลงลาปลาซ.

The same family as ข้อ 3 with the initial point at x₀ = 0:
y = x² + 3x + 2 + e^{−x}, coefficients of (x², x, 1, e^{−x}) = (1, 3, 2, 1).
``solve`` and ``check`` are ข้อ 3's closed form and its RK4 fit.
"""

from . import q03

PARAMS = {"p": 2.0, "q": 5.0, "x0": 0.0, "y0": 3.0, "v0": 2.0}
ANSWER = (1.0, 3.0, 2.0, 1.0)
VARIANTS = [{"y0": 1.0}, {"p": -2.0, "v0": 0.0}, {"q": 1.0, "y0": 0.0, "v0": 1.0}]
TOL = q03.TOL
solve = q03.solve
check = q03.check
