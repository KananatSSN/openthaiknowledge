"""ข้อ 1.1 — φ(x) = (cos x + i sin x)^k (k = 2) = cis(kx) on (R, +): a homomorphism; Ker φ = {x : kx ∈ 2πZ} = ⟨2π/k⟩ = ⟨π⟩.

The answer is (verdict, the kernel's positive generator). ``check`` tests φ(x + y) = φ(x)φ(y) at random points and finds the first
x > 0 with φ(x) = 1 by scanning and golden-section search.
"""

import math
import random

PARAMS = {"k": 2}
ANSWER = ("homomorphism", math.pi)
VARIANTS = [{"k": 1}, {"k": 3}, {"k": 4}]
TOL = 1e-7


def solve(k=2):
    return ("homomorphism", 2 * math.pi / k)


def check(k=2):
    def phi(x):
        return (math.cos(x) + 1j * math.sin(x)) ** k

    rng = random.Random(14)
    hom = all(abs(phi(x + y) - phi(x) * phi(y)) < 1e-9 for x, y in ((rng.uniform(-5, 5), rng.uniform(-5, 5)) for _ in range(60)))

    def gap(x):
        return abs(phi(x) - 1)

    step, x = 0.01, 0.01
    while not (gap(x) < gap(x - step) and gap(x) <= gap(x + step) and gap(x) < 0.05):
        x += step
    lo, hi = x - step, x + step
    g = (math.sqrt(5) - 1) / 2
    for _ in range(200):
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, b) if gap(a) < gap(b) else (a, hi)
    return ("homomorphism" if hom else "not a homomorphism", (lo + hi) / 2)
