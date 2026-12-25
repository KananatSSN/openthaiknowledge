"""ข้อ 27 — 9 = |z₁|² + |z₂|² + 2·3 gives 3, the key. The item is flawed: |z₁z̄₂| = 5 needs |z₁|² + |z₂|² ≥ 10, so no such numbers exist.

``s``, ``re`` and ``im`` are the 3, 3 and 4. ``check`` solves t + |w|²/t + 2·re = s² for t = |z₁|²; in the printed case t is not real, which
shows the flaw, but the sum is the same."""
import cmath

PARAMS = {'s': 3, 're': 3, 'im': 4}
ANSWER = 3
VARIANTS = [{'s': 5}, {'s': 7, 're': 0}, {'s': 2, 're': -5, 'im': 0}]


def solve(s, re, im):
    return s * s - 2 * re


def check(s, re, im):
    w2 = re * re + im * im
    b = s * s - 2 * re
    t = (b + cmath.sqrt(b * b - 4 * w2)) / 2
    assert abs(t + w2 / t + 2 * re - s * s) < 1e-9
    if abs(t.imag) < 1e-12:                               # the numbers exist
        z1 = cmath.sqrt(t)
        z2 = complex(re, -im) / z1
        assert abs(abs(z1 + z2) - s) < 1e-9
        return abs(z1) ** 2 + abs(z2) ** 2
    return (t + w2 / t).real
