"""ข้อ 5 — Z₄ × Z₉: (1) (2, 1) + (2, 8) = (0, 0): true; (2) ∘((0, 3)) = 3, index 36/3 = 12: true; (3) "∘((0, 3)) = 6": false; (4) cyclic
since gcd(4, 9) = 1: true; (5) τ(36) = 9 subgroups: true.

``solve`` uses the formulas; ``check`` works by brute force (orders by iteration, subgroups collected as ⟨g⟩, since the group is
cyclic). The answer is the tuple of false options. (The parameter is the printed order in option 3.)
"""

import math

PARAMS = {"claim": 6}
ANSWER = (3,)
VARIANTS = [{"claim": 3}, {"claim": 9}, {"claim": 2}]


def solve(claim=6):
    o = 9 // math.gcd(3, 9)
    stmts = {1: True, 2: 36 // o == 12, 3: o == claim, 4: math.gcd(4, 9) == 1,
             5: sum(1 for d in range(1, 37) if 36 % d == 0) == 9}
    return tuple(k for k, v in stmts.items() if not v)


def check(claim=6):
    def orbit(x, y):
        S, a, b = set(), 0, 0
        while (a, b) not in S:
            S.add((a, b))
            a, b = (a + x) % 4, (b + y) % 9
        return frozenset(S)

    o = len(orbit(0, 3))
    subs = {orbit(x, y) for x in range(4) for y in range(9)}
    stmts = {1: ((2 + 2) % 4, (1 + 8) % 9) == (0, 0), 2: 36 / o == 12, 3: o == claim,
             4: max(len(S) for S in subs) == 36, 5: len(subs) == 9}
    return tuple(k for k, v in stmts.items() if not v)
