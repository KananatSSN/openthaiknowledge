"""ข้อ 2 — any two of the sets share a number: 1 is true. A union is a set of numbers, not 𝒰; a proper subset is never found; y = x spoils 4.

``U`` are the members of 𝒰. The answer lists the true choices. ``check`` runs through all pairs with bit masks."""
PARAMS = {'U': ((1, 2), (1, 3), (2, 3))}
ANSWER = (1,)
VARIANTS = [{'U': ((1,), (1, 2))}, {'U': ((1,), (2,))}, {'U': ((1,), (2,), (1, 2))}]


def solve(U):
    # a smallest set has no proper subset, so 3 fails for every finite 𝒰
    return (1,) if all(set(x) & set(y) for x in U for y in U) else ()


def check(U):
    M = [sum(1 << k for k in x) for x in U]
    inside = lambda y, x: y != x and y & ~x == 0
    right = (all(x & y for x in M for y in M), False, all(any(inside(y, x) for y in M) for x in M),
             any(all(inside(y, x) for y in M) for x in M))
    return tuple(i for i, r in enumerate(right, 1) if r)
