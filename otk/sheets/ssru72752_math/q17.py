"""ข้อ 10.2 — in Z₃[x]/⟨x² + 1⟩, (2x − 1)⁻¹ = (2x + 2)⁻¹: with x² = −1, (u₀ + u₁x)⁻¹ = (u₀ − u₁x)/(u₀² + u₁²) = (2 − 2x)/8 = (2 + x)·2 = 1 + 2x.

The answer is (a, b) for a + bx. ``check`` searches the quotient.
"""

PARAMS = {"u": (2, 2)}
ANSWER = (1, 2)
VARIANTS = [{"u": (1, 1)}, {"u": (0, 1)}, {"u": (1, 2)}]


def solve(u=(2, 2)):
    u0, u1 = u
    inv = pow((u0 * u0 + u1 * u1) % 3, -1, 3)
    return (u0 * inv % 3, -u1 * inv % 3)


def check(u=(2, 2)):
    for a in range(3):
        for b in range(3):
            if ((u[0] * a - u[1] * b) % 3, (u[0] * b + u[1] * a) % 3) == (1, 0):
                return (a, b)
    return None
