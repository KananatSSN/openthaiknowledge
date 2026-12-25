"""ข้อ 24 — z₁ − z₂ is perpendicular to the direction half-way between z₁ and z₂, so z₁z₂/|z₁z₂| = −(a + i)²/(1 + a²): −2a/(1 + a²).

The answer is that formula at ``a`` = 2, which is −4/5. ``check`` builds z₁ and z₂."""
from fractions import Fraction

PARAMS = {'a': 2}
ANSWER = Fraction(-4, 5)
VARIANTS = [{'a': 1}, {'a': 0}, {'a': -3}]


def solve(a):
    return Fraction(-2 * a, 1 + a * a)


def check(a):
    d = complex(a, 1)
    out = []
    for s in (0.7, -2.3, 5):                              # the middle is s·i·d, so |z₁| = |z₂|
        z, w = s * 1j * d + d / 2, s * 1j * d - d / 2
        assert abs(abs(z) - abs(w)) < 1e-9 and abs(z - w - d) < 1e-9
        out.append((z * w / abs(z * w)).imag)
    return out[0] if max(out) - min(out) < 1e-9 else None
