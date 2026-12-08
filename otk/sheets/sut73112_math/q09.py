"""ข้อ 9–12 — รูปของ y_p สำหรับ y″ + p y′ + q y = xⁿ e^{rx} (r อาจเป็นจำนวนเชิงซ้อนสำหรับ sin/cos).

If r is a root of λ² + pλ + q of multiplicity s, y_p = x^s(A₀ + … + Aₙxⁿ)e^{rx}; the answer
is (lowest, highest) power of x: (s, s + n). ข้อ 9: y″ − 3y′ = x e^{−3x} → (0, 1),
y_p = (A + Bx)e^{−3x}. ``check`` fits trial forms by least squares (shared ``yp_powers``).
"""

from otk.sheets._shared.calculus import yp_powers

PARAMS = {"p": -3.0, "q": 0.0, "r": -3.0, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": 3.0}, {"r": 0.0, "n": 0}, {"p": -4.0, "q": 3.0, "n": 2}]


def solve(p=-3.0, q=0.0, r=-3.0, n=1):
    r = complex(r)
    s = 0
    if abs(r * r + p * r + q) < 1e-12:
        s = 2 if abs(2 * r + p) < 1e-12 else 1
    return (s, s + n)


def check(p=-3.0, q=0.0, r=-3.0, n=1):
    return yp_powers(p, q, r, n)
