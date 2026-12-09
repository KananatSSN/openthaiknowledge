"""ข้อ 6 — φ : Z → Z₁₀ a homomorphism with φ(3) = 5: φ(12) = 4φ(3) = 20 ≡ 0.

The answer is φ(12). ``check`` tries every homomorphism x ↦ kx mod 10 that sends 3 to 5 and evaluates it at 12.
"""

PARAMS = {"v": 5, "x": 12}
ANSWER = 0
VARIANTS = [{"v": 3}, {"x": 7, "v": 9}, {"v": 6, "x": 9}]


def solve(v=5, x=12):
    """x must be a multiple of 3 for this route; otherwise use φ(1) = 3⁻¹·v (3·7 ≡ 1 mod 10)."""
    return (x // 3) * v % 10 if x % 3 == 0 else 7 * v * x % 10


def check(v=5, x=12):
    vals = {k * x % 10 for k in range(10) if 3 * k % 10 == v}
    return vals.pop() if len(vals) == 1 else None
