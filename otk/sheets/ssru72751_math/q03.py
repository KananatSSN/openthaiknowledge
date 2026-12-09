"""ข้อ 2.1 — a ∗ b = ab² mod 5 on {1, 2, 3, 4}: rows 1: 1 4 4 1; 2: 2 3 3 2; 3: 3 2 2 3; 4: 4 1 1 4.

The answer is the rows. ``solve`` uses b² mod 5 ∈ {1, 4}; ``check`` multiplies out.
"""

PARAMS = {"p": 5}
ANSWER = ((1, 4, 4, 1), (2, 3, 3, 2), (3, 2, 2, 3), (4, 1, 1, 4))
VARIANTS = [{"p": 7}, {"p": 3}, {"p": 11}]


def solve(p=5):
    sq = {b: pow(b, 2, p) for b in range(1, p)}
    return tuple(tuple(a * sq[b] % p for b in range(1, p)) for a in range(1, p))


def check(p=5):
    return tuple(tuple(a * b * b % p for b in range(1, p)) for a in range(1, p))
