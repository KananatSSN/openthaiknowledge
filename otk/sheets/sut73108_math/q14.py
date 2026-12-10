"""ข้อ 14 — y″ + 6y′ + 9y = 54321e^{−3x}: −3 is a double root, y_p = Ax²e^{−3x} → (2, 2). ข้อ 13's family."""

from . import q13

PARAMS = {"p": 6.0, "q": 9.0, "r": -3.0, "n": 0, "k": 54321.0}
ANSWER = (2, 2)
VARIANTS = [{"r": 3.0}, {"n": 1}, {"p": 4.0, "q": 3.0}]
solve = q13.solve
check = q13.check
