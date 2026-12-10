"""ข้อ 12 test bed: G₁ a permutation group, φ(g) = σgσ⁻¹ an isomorphism onto G₂ = σG₁σ⁻¹ ⊂ S₄; K runs over the normal subgroups of G₁
and N = φ(K)."""

from otk.sheets.ssru72745_math._grp import closure, compose, cycle, inverse
from otk.sheets.ssru72745_math.q28 import _group

SIGMA = cycle(4, 1, 2)


def pairs(G):
    n, els = _group(G)
    s = SIGMA + tuple(range(4, n)) if n > 4 else SIGMA[:n] if n == 4 else tuple(range(n))
    if n == 3:
        s = (1, 0, 2)
    G2 = {compose(compose(s, g), inverse(s)) for g in els}
    subs = {closure([a, b], n) for a in els for b in els}
    for K in subs:
        if all(compose(compose(g, k), inverse(g)) in K for g in els for k in K):
            yield K, frozenset(compose(compose(s, k), inverse(s)) for k in K), G2


def is_subgroup(N, n):
    return bool(N) and all(compose(a, inverse(b)) in N for a in N for b in N)


def is_normal(N, G2):
    return all(compose(compose(g, x), inverse(g)) in N for g in G2 for x in N)
