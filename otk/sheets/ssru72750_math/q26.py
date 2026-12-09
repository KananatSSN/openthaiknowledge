"""ข้อ 18.2 — in Z₃[x]/⟨x² + x + 2⟩: (x + 1)·x = x² + x = −2 = 1, so (x + 1)⁻¹ = x.

The answer is (a, b) for the inverse a + bx of u₀ + u₁x ((1, 1) as printed). ``solve`` divides the conjugate (u₀ − u₁) − u₁x by the norm
u₀² − u₀u₁ + 2u₁²; ``check`` searches the quotient.
"""

PARAMS = {"u": (1, 1)}
ANSWER = (0, 1)
VARIANTS = [{"u": (0, 1)}, {"u": (2, 0)}, {"u": (1, 2)}]
C = 2


def solve(u=(1, 1)):
    u0, u1 = u
    N = (u0 * u0 - u0 * u1 + C * u1 * u1) % 3
    inv = pow(N, -1, 3)
    return (((u0 - u1) * inv) % 3, (-u1 * inv) % 3)


def check(u=(1, 1)):
    for a in range(3):
        for b in range(3):
            a0, a1, a2 = u[0] * a, u[0] * b + u[1] * a, u[1] * b
            if ((a0 - C * a2) % 3, (a1 - a2) % 3) == (1, 0):
                return (a, b)
    return None
