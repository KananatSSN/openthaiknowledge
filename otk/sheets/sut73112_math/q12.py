"""ข้อ 12 — y″ − 4y′ + 3y = x cos 3x + sin 3x: ±3i are not roots → (0, 1), y_p = (A + Bx) sin 3x + (C + Dx) cos 3x. ข้อ 9's family (r = 3j)."""

from . import q09

PARAMS = {"p": -4.0, "q": 3.0, "r": 3j, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"q": 9.0, "p": 0.0}, {"n": 0}, {"r": 2j}]
solve = q09.solve
check = q09.check
