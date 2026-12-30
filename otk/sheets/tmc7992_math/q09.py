"""ข้อ 9 — z₁ = 10³ − i³ = 1000 + i and z₂ is its conjugate: all four hold.

``check`` multiplies the numbers; k is the 10 in 10i of z₁ (and −k in z₂)."""
PARAMS = {'k': 10}
ANSWER = 4
VARIANTS = [{'k': -10}]


def solve(k=10):
    # always conjugates, with Im z₁ = 10k − 99
    return 3 + (10 * k > 99)


def check(k=10):
    z1, z2 = complex(10, -1) * complex(99, k), complex(10, 1) * complex(99, -k)
    return sum((abs(abs(z1) - abs(z2)) < 1e-9, z1.real == z2.real, z1.imag > z2.imag, (z1 * z2).imag == 0))
