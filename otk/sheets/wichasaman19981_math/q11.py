"""ข้อ 11 — z₁z̄₁ = 9; |z₂||z₃|/|z₁| = 2/3; the long sum has modulus 6|z₁ + z₂ + z₃|, so it gives 3, not 6.

r₁, r₂, r₃ are the moduli; the claims stay 9, 6, and 18 ⇒ 6. The answer lists the true statements.
``check`` evaluates the expressions at random arguments."""
import cmath
import random

PARAMS = {'r1': 3, 'r2': 2, 'r3': 1}
ANSWER = 'ก'
VARIANTS = [{'r2': 6, 'r3': 3}, {'r2': 1}, {'r1': 1, 'r2': 3}]


def solve(r1=3, r2=2, r3=1):
    truth = {'ก': r1 * r1 == 9, 'ข': r2 * r3 == 6 * r1, 'ค': r1 * r2 * r3 * 6 == 18}
    return ', '.join(k for k, t in truth.items() if t)


def check(r1=3, r2=2, r3=1):
    rng, seen = random.Random(11), []
    for _ in range(50):
        z1, z2, z3 = (cmath.rect(r, rng.uniform(0, 6.28)) for r in (r1, r2, r3))
        c1, c2, c3 = z1.conjugate(), z2.conjugate(), z3.conjugate()
        big = abs(z1 * z2 * z3 * c3 + z1 * z2 * c2 * z3 + z1 * c1 * z2 * z3)
        seen.append((abs(z1 * c1 - 9) < 1e-9,
                     abs(abs(1 / z1 * -z2 * c3) - 6) < 1e-9,
                     abs(18 * abs(z1 + z2 + z3) / big - 6) < 1e-6))      # scale big to 18
    return ', '.join(k for i, k in enumerate(('ก', 'ข', 'ค')) if all(s[i] for s in seen))
