"""ข้อ 1.2 — G ≅ Z₂ × Z₃: |G| = 2·3 = 6.

The answer is |G|. ``check`` lists Z_m × Z_n.
"""

PARAMS = {"m": 2, "n": 3}
ANSWER = 6
VARIANTS = [{"m": 4}, {"n": 5}, {"m": 3, "n": 3}]


def solve(m=2, n=3):
    return m * n


def check(m=2, n=3):
    return len({(a, b) for a in range(m) for b in range(n)})
