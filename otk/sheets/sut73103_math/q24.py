"""ข้อ 24 — รูปของ y_p สำหรับ y″ + 4y = 3 sin x: ±i are not roots, y_p = A cos x + B sin x → (0, 0). ข้อ 20's family."""

from . import q20

PARAMS = {"p": 0.0, "q": 4.0, "r": complex(0, 1), "n": 0}
ANSWER = (0, 0)
VARIANTS = [{"r": complex(0, 2)}, {"n": 1}, {"q": 1.0, "r": complex(0, 3)}]
solve = q20.solve
check = q20.check
