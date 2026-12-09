"""ข้อ 16.1 — Z₁₇* is cyclic of order 16; g generates it iff g⁸ ≠ 1: the generators are 3, 5, 6, 7, 10, 11, 12, 14 (3 is the first).

The answer is the tuple of generators. ``solve`` uses g^((p−1)/q) ≠ 1 for each prime q | p − 1; ``check`` counts each orbit.
"""

PARAMS = {"p": 17}
ANSWER = (3, 5, 6, 7, 10, 11, 12, 14)
VARIANTS = [{"p": 7}, {"p": 11}, {"p": 13}]


def solve(p=17):
    n, qs, m, q = p - 1, [], p - 1, 2
    while m > 1:
        if m % q == 0:
            qs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    return tuple(g for g in range(2, p) if all(pow(g, n // q, p) != 1 for q in qs))


def check(p=17):
    out = []
    for g in range(1, p):
        S, x = set(), 1
        while x not in S:
            S.add(x)
            x = x * g % p
        if len(S) == p - 1:
            out.append(g)
    return tuple(out)
