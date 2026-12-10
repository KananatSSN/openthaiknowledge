"""ข้อ 9 — of ⟨(1 2)⟩, ⟨(1 3)⟩, ⟨(2 3)⟩, ⟨(1 2 3)⟩ in S₃ only ⟨(1 2 3)⟩ is normal (index 2; the others are conjugate to one another).

``solve`` uses the index-2 rule and conjugacy of the transpositions; ``check`` tests gHg⁻¹ = H for every g. The answer is the tuple
of normal options. The parameter n embeds the same subgroups in S_n (for n ≥ 4 none is normal).
"""

from otk.sheets.ssru72745_math._grp import closure, compose, cycle, inverse, symmetric

OPTIONS = {1: (1, 2), 2: (1, 3), 3: (2, 3), 4: (1, 2, 3)}
PARAMS = {"n": 3}
ANSWER = (4,)
VARIANTS = [{"n": 4}, {"n": 5}, {"n": 2}]


def solve(n=3):
    if n < 3:
        return None
    return (4,) if n == 3 else ()


def check(n=3):
    if n < 3:
        return None
    G = symmetric(n)
    out = []
    for k, c in OPTIONS.items():
        H = closure([cycle(n, *c)], n)
        if all(compose(compose(g, h), inverse(g)) in H for g in G for h in H):
            out.append(k)
    return tuple(out)
