"""ข้อ 21 — The roots are cis 60°, 120°, 240°, 300°; two conjugate and two opposite pairs of the six have a real sum: 2/3.

``check`` finds the roots by iteration; k is half the degree of z²ᵏ + … + z² + 1."""
from itertools import combinations

PARAMS = {'k': 2}
ANSWER = 2 / 3
VARIANTS = [{'k': 3}]


def solve(k=2):
    # the roots are the numbers of order dividing 2k + 2 without ±1; each one above the axis pairs with those of
    # opposite height: itself mirrored and, unless it is i, its opposite
    return (2 * k - k % 2) / (k * (2 * k - 1))


def check(k=2):
    r = [complex(0.4, 0.9) ** j for j in range(2 * k)]
    for _ in range(300):
        for i in range(2 * k):
            rest = 1
            for j in range(2 * k):
                if j != i:
                    rest *= r[i] - r[j]
            r[i] -= sum(r[i] ** (2 * e) for e in range(k + 1)) / rest
    pairs = list(combinations(r, 2))
    return sum(abs((a + b).imag) < 1e-9 for a, b in pairs) / len(pairs)
