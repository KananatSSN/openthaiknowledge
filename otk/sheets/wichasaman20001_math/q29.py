"""ข้อ 29 — the ratio is cis(−5π/8)/cis(−3π/4) = cis(π/8); (cis π/8)ᵏ = i needs kπ/8 ≡ π/2 (mod 2π), k ≡ 4 (mod 16): 4, 20, …, 100,
seven values.

The answer is |B|. ``check`` raises the complex number numerically."""

import cmath
import math

PARAMS = {'p': 5, 'q': 6, 'N': 100}                  # angles p·π/8 and q·π/8
ANSWER = 7
VARIANTS = [{'N': 50}, {'p': 7}, {'p': 2, 'q': 6, 'N': 40}]


def solve(p=5, q=6, N=100):
    step = (q - p) % 16                               # argument (q − p)π/8
    return sum(1 for k in range(1, N + 1) if (k * step - 4) % 16 == 0)


def check(p=5, q=6, N=100):
    w = cmath.rect(1, -p * math.pi / 8) / cmath.rect(1, -q * math.pi / 8)
    return sum(1 for k in range(1, N + 1) if abs(w ** k - 1j) < 1e-9)
