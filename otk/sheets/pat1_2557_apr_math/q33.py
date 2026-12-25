"""ข้อ 33 — cos 5θ = 16 cos⁵ θ − 20 cos³ θ + 5 cos θ: 256 + 400 + 25 = 681.

The angle is nθ. ``check`` expands (cos θ + i sin θ)ⁿ."""
from math import comb

PARAMS = {'n': 5}
ANSWER = 681
VARIANTS = [{'n': 3}, {'n': 4}, {'n': 7}]


def solve(n):
    a, b = [1], [0, 1]                                   # cos(k + 1)θ = 2 cos θ cos kθ − cos(k − 1)θ
    for _ in range(n - 1):
        new = [0] + [2 * v for v in b]
        for i, v in enumerate(a):
            new[i] -= v
        a, b = b, new
    return sum(v * v for v in b)


def check(n):
    out = [0] * (n + 1)
    for j in range(0, n + 1, 2):                         # C(n, j) cⁿ⁻ʲ (is)ʲ with s² = 1 − c²
        for m in range(j // 2 + 1):
            out[n - j + 2 * m] += (-1) ** (j // 2) * comb(n, j) * comb(j // 2, m) * (-1) ** m
    return sum(v * v for v in out)
