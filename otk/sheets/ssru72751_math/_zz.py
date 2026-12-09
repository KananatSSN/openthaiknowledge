"""Z_m × Z_n as an additive group: cyclic subgroups by brute force."""


def orbit(x, y, m, n):
    S, a, b = set(), 0, 0
    while (a, b) not in S:
        S.add((a, b))
        a, b = (a + x) % m, (b + y) % n
    return frozenset(S)


def subgroups(m, n):
    """All subgroups, for a cyclic Z_m × Z_n (each is ⟨g⟩)."""
    return {orbit(x, y, m, n) for x in range(m) for y in range(n)}
