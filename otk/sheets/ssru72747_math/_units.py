"""Z_n* for n with a cyclic unit group: generators and subgroups, by formula and by brute force."""

from math import gcd


def units(n):
    return [a for a in range(1, n) if gcd(a, n) == 1]


def phi(n):
    return len(units(n))


def generators(n):
    """g generates iff g^(φ/q) ≠ 1 for each prime q | φ (only for cyclic Z_n*)."""
    f = phi(n)
    qs = [q for q in range(2, f + 1) if f % q == 0 and all(q % r for r in range(2, q))]
    gens = tuple(g for g in units(n) if all(pow(g, f // q, n) != 1 for q in qs))
    return gens if gens else None


def orbit(g, n):
    S, x = set(), 1
    while x not in S:
        S.add(x)
        x = x * g % n
    return frozenset(S)


def subgroups(n):
    """One subgroup per divisor d of φ: {x : x^d = 1}."""
    f = phi(n)
    return tuple(tuple(x for x in units(n) if pow(x, d, n) == 1) for d in range(1, f + 1) if f % d == 0)


def subgroups_brute(n):
    return tuple(sorted({tuple(sorted(orbit(g, n))) for g in units(n)}, key=lambda s: (len(s), s)))
