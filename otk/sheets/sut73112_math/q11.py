"""ข้อ 11 — y″ − 4y′ + 3y = x²e^{−3x}: −3 is not a root → (0, 2). ข้อ 9's family (r = -3.0)."""

from . import q09

PARAMS = {"p": -4.0, "q": 3.0, "r": -3.0, "n": 2}
ANSWER = (0, 2)
VARIANTS = [{"r": 3.0}, {"n": 1}, {"p": 6.0, "q": 9.0}]
solve = q09.solve
check = q09.check
