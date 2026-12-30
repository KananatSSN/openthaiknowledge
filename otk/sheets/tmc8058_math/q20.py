"""ข้อ 20 — (z₁z₂)³ = 2 and z₁z₂(z₁ − z₂) = 2i, so |1/z₁ − 1/z₂| = 2/|z₁z₂|² = 2/∛4 = ∛2.

``check`` finds z₁ and z₂ in polar form; b is the imaginary part, with 1 ± bi on the right sides."""
from cmath import exp, phase

PARAMS = {'b': 1}
ANSWER = 2 ** (1 / 3)
VARIANTS = [{'b': 2}]


def solve(b=1):
    return 2 * b / (1 + b * b) ** (2 / 3)


def check(b=1):
    p, q = complex(1, b), complex(1, -b)
    values = set()
    for k in range(3):
        # z₁³ = p²/q
        w = p * p / q
        z1 = abs(w) ** (1 / 3) * exp(1j * (phase(w) + 2 * 3.141592653589793 * k) / 3)
        z2 = p / z1 ** 2
        assert abs(z1 * z2 ** 2 - q) < 1e-9
        values.add(round(abs(1 / z1 - 1 / z2), 9))
    assert len(values) == 1
    return values.pop()
