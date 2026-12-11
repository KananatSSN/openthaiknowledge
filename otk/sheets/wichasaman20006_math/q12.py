"""ข้อ 12 — the other cube roots are z₁·cis 120° and z₁·cis 240°, so z₂z₃ = z₁²·cis 360° = 2 cis 30° = √3 + i.

z₁ = √r2 · cis(theta°), n-th roots; the answer is (real, imaginary). ``check`` forms w = z₁ⁿ, takes all its n-th
roots numerically, drops z₁ and multiplies the rest."""
import cmath
import math

PARAMS = {'r2': 2, 'theta': 15, 'n': 3}
ANSWER = (math.sqrt(3), 1.0)
TOL = 1e-9
VARIANTS = [{'theta': 40}, {'r2': 4, 'theta': 30, 'n': 4}, {'r2': 1, 'theta': 10, 'n': 5}]


def solve(r2=2, theta=15, n=3):
    # Π_{k=1}^{n−1} z₁ cis(360k/n) = z₁^(n−1) · cis(180(n − 1))
    mod = math.sqrt(r2) ** (n - 1)
    ang = math.radians((n - 1) * theta + 180 * (n - 1))
    return (mod * math.cos(ang), mod * math.sin(ang))


def check(r2=2, theta=15, n=3):
    z1 = cmath.rect(math.sqrt(r2), math.radians(theta))
    w = z1 ** n
    r, phi = cmath.polar(w)
    roots = [cmath.rect(r ** (1 / n), (phi + 2 * math.pi * k) / n) for k in range(n)]
    others = [z for z in roots if abs(z - z1) > 1e-9]
    assert len(others) == n - 1
    p = 1
    for z in others:
        p *= z
    return (p.real, p.imag)
