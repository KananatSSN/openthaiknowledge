"""ข้อ 21 — r(x) = 2549 x e^{−2x}: −2 is not a root of λ² − 4λ + 4, so y_p = (A₀ + A₁x)e^{−2x} → (0, 1). ข้อ 20's family."""

from . import q20

PARAMS = {"p": -4.0, "q": 4.0, "r": -2.0, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": 2.0}, {"n": 2}, {"p": 4.0}]
solve = q20.solve
check = q20.check
