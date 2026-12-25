"""ข้อ 14 — z + 2i is 2 cis 30°, 2 cis 150° or 2 cis 270°, so z = ±√3 − i or −4i: 2 + 2 + 4 = 8.

The equation is (z + ci)³ = w·i. ``check`` finds the three roots together by iteration."""
import cmath
import math

PARAMS = {'c': 2, 'w': 8}
ANSWER = 8
VARIANTS = [{'c': 1}, {'c': 4, 'w': 64}, {'c': 0}]


def solve(c, w):
    r = w ** (1 / 3)
    return sum(math.hypot(r * math.cos(math.radians(t)), r * math.sin(math.radians(t)) - c) for t in (30, 150, 270))


def check(c, w):
    f = lambda z: (z + c * 1j) ** 3 - w * 1j
    roots = [cmath.rect(3 + k, 0.4 + 2 * k) for k in range(3)]
    for _ in range(500):
        for i in range(3):
            others = 1
            for j in range(3):
                if j != i:
                    others *= roots[i] - roots[j]
            roots[i] -= f(roots[i]) / others
    assert all(abs(f(z)) < 1e-9 for z in roots)
    return sum(abs(z) for z in roots)
