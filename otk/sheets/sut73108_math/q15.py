"""ข้อ 15 — y″ − 4y′ + 3y = 888xe^{3x}: 3 is a simple root, y_p = (Ax + Bx²)e^{3x} → (1, 2). ข้อ 13's family."""

from . import q13

PARAMS = {"p": -4.0, "q": 3.0, "r": 3.0, "n": 1, "k": 888.0}
ANSWER = (1, 2)
VARIANTS = [{"r": 1.0, "n": 0}, {"r": 2.0}, {"n": 2}]
solve = q13.solve
check = q13.check
