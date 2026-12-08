"""ข้อ 34 — y″ + 2y′ + y = 9e^{2x}, y(0) = 2, y′(0) = 3 ด้วยการแปลงลาปลาซ: y = (2x + 1)e^{−x} + e^{2x}.

ข้อ 32's family with the data at 0; answer (1, 2, 1) on (e^{−x}, x e^{−x}, e^{2x}).
"""

from .q32 import TOL, check, solve  # noqa: F401

PARAMS = {"F": 9.0, "m": 2.0, "x0": 0.0, "y0": 2.0, "v0": 3.0}
ANSWER = (1.0, 2.0, 1.0)
VARIANTS = [{"F": 4.0}, {"y0": 0.0}, {"m": -2.0, "v0": 0.0}]
