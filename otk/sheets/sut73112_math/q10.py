"""ข้อ 10 — y″ − 3y′ = x e^{3x}: 3 is a simple root → (1, 2), y_p = (Ax + Bx²)e^{3x}. ข้อ 9's family (r = 3.0)."""

from . import q09

PARAMS = {"p": -3.0, "q": 0.0, "r": 3.0, "n": 1}
ANSWER = (1, 2)
VARIANTS = [{"r": -3.0}, {"n": 2}, {"p": -6.0, "q": 9.0}]
solve = q09.solve
check = q09.check
