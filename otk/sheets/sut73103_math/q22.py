"""ข้อ 22 — r(x) = 7×10⁻¹² x e^{−2x} cos x: −2 ± i are not roots, so y_p = e^{−2x}((A₀ + A₁x)cos x + (B₀ + B₁x)sin x) → (0, 1). ข้อ 20's family."""

from . import q20

PARAMS = {"p": -4.0, "q": 4.0, "r": complex(-2, 1), "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": complex(2, 1)}, {"n": 0}, {"p": 4.0, "q": 5.0}]
solve = q20.solve
check = q20.check
