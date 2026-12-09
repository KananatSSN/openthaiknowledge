"""ข้อ 1.4 — the subrings of Z₂₀₀ (without requiring 1) are the additive subgroups dZ₂₀₀: τ(200) = τ(2³5²) = 12.

The answer is the count. ``check`` collects the additive subgroups ⟨k⟩ and keeps those closed under multiplication.
"""

PARAMS = {"n": 200}
ANSWER = 12
VARIANTS = [{"n": 12}, {"n": 97}, {"n": 360}]
NOTE = "Read with subrings not required to contain 1, as the transcriber did."


def solve(n=200):
    return sum(1 for d in range(1, n + 1) if n % d == 0)


def check(n=200):
    subs = {frozenset(k * j % n for j in range(n)) for k in range(n)}
    return sum(1 for S in subs if all(a * b % n in S for a in S for b in S))
