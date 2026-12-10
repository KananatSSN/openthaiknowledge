"""ข้อ 16 — y″ − 4y′ + 3y = 168x²e^{−3x}: −3 is not a root, y_p = (A + Bx + Cx²)e^{−3x} → (0, 2). ข้อ 13's family."""

from . import q13

PARAMS = {"p": -4.0, "q": 3.0, "r": -3.0, "n": 2, "k": 168.0}
ANSWER = (0, 2)
VARIANTS = [{"r": 1.0}, {"n": 0}, {"p": 6.0, "q": 9.0}]
solve = q13.solve
check = q13.check
