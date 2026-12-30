"""ข้อ 101 — w₂² = cis 240° = w₃, so the value is w₁ = 1.

``check`` finds the roots by Newton steps and sorts them by quadrant; p is the power of w₂."""
PARAMS = {'p': 2}
ANSWER = (1, 0)
VARIANTS = [{'p': 1}]


def solve(p=2):
    return (1, 0) if p % 3 == 2 else (1, 3 ** 0.5)


def check(p=2):
    def root(z):
        for _ in range(60):
            z -= (z ** 3 - 1) / (3 * z * z)
        return z
    first, second, third = root(complex(2, 0)), root(complex(-1, 1)), root(complex(-1, -1))
    assert second.real < 0 < second.imag and third.real < 0 and third.imag < 0
    w = first + second ** p - third
    return round(w.real, 12) + 0.0, round(w.imag, 12) + 0.0
