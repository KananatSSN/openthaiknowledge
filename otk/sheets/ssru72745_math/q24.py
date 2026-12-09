"""ข้อ 16.3 — the subgroup lattice of Z₁₇*: one subgroup per divisor of 16, so a chain 1 ⊂ 2 ⊂ 4 ⊂ 8 ⊂ 16 (by order).

A drawing item; the answer records the lattice's covering pairs by subgroup order. ``solve`` uses the divisor lattice (d covered
by e when e/d is prime); ``check`` finds the subgroups by brute force and their covering inclusions.
"""

PARAMS = {"p": 17}
ANSWER = ((1, 2), (2, 4), (4, 8), (8, 16))
VARIANTS = [{"p": 7}, {"p": 13}, {"p": 11}]
NOTE = "A lattice drawing; recorded as its covering pairs (by subgroup order)."


def solve(p=17):
    n = p - 1
    divs = [d for d in range(1, n + 1) if n % d == 0]

    def prime(k):
        return k > 1 and all(k % q for q in range(2, int(k ** 0.5) + 1))

    return tuple(sorted((d, e) for d in divs for e in divs if e % d == 0 and prime(e // d)))


def check(p=17):
    subs = set()
    for g in range(1, p):
        S, x = set(), 1
        while x not in S:
            S.add(x)
            x = x * g % p
        subs.add(frozenset(S))
    covers = []
    for A in subs:
        for B in subs:
            if A < B and not any(A < C < B for C in subs):
                covers.append((len(A), len(B)))
    return tuple(sorted(covers))
