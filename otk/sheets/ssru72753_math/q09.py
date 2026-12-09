"""ข้อ 1.9 — [Z₆ × Z₈ : ⟨(2, 2)⟩]: ∘((2, 2)) = lcm(3, 4) = 12, index 48/12 = 4.

The answer is the index. ``check`` counts the cosets of ⟨g⟩ by brute force.
"""

from math import gcd, lcm

PARAMS = {"g": (2, 2), "m": 6, "n": 8}
ANSWER = 4
VARIANTS = [{"g": (1, 1)}, {"g": (3, 4)}, {"g": (0, 2)}]


def solve(g=(2, 2), m=6, n=8):
    return m * n // lcm(m // gcd(g[0], m), n // gcd(g[1], n))


def check(g=(2, 2), m=6, n=8):
    H, a, b = set(), 0, 0
    while (a, b) not in H:
        H.add((a, b))
        a, b = (a + g[0]) % m, (b + g[1]) % n
    return len({frozenset(((x + h[0]) % m, (y + h[1]) % n) for h in H) for x in range(m) for y in range(n)})
