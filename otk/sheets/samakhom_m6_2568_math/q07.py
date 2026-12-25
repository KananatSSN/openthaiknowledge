"""ข้อ 7 — p₁ is true, p₂ false and p₅ true; p₃ and p₄ are free, so n goes from 2 to 4: 6.

``m`` is the number of propositions 5; the middle part is ~p₃ ∨ p₄ ∨ … ∨ pₘ and the last p₁ → pₘ. ``check`` goes through all cases."""
from itertools import product

PARAMS = {'m': 5}
ANSWER = 6
VARIANTS = [{'m': 4}, {'m': 6}, {'m': 9}]


def solve(m):
    return 2 + (m - 1)


def check(m):
    counts = [sum(p) for p in product((0, 1), repeat=m)
              if not p[0] <= p[1] and (not p[2] or any(p[3:])) and p[0] <= p[-1]]
    return max(counts) + min(counts)
