"""ข้อ 8.2 — the subgroups of Z₂ × Z₂₅ ≅ Z₅₀: one per divisor of 50, of orders 1, 2, 5, 10, 25, 50.

The answer is the subgroup orders. ``check`` collects the distinct ⟨g⟩.
"""

from ._zz import subgroups

PARAMS = {"m": 2, "n": 25}
ANSWER = (1, 2, 5, 10, 25, 50)
VARIANTS = [{"m": 3, "n": 4}, {"m": 4, "n": 9}, {"m": 7, "n": 2}]


def solve(m=2, n=25):
    N = m * n
    return tuple(d for d in range(1, N + 1) if N % d == 0)


def check(m=2, n=25):
    return tuple(sorted(len(S) for S in subgroups(m, n)))
