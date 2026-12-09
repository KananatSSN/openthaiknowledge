"""ข้อ 16.2 — Z₁₇* is cyclic of order 16, so it has one subgroup of each order d | 16, {x : x^d = 1}: {1}; {1, 16}; {1, 4, 13, 16};
{1, 2, 4, 8, 9, 13, 15, 16}; Z₁₇*.

The answer is the subgroups as sorted tuples, smallest first. ``check`` collects the distinct ⟨x⟩ by brute force.
"""

PARAMS = {"p": 17}
ANSWER = ((1,), (1, 16), (1, 4, 13, 16), (1, 2, 4, 8, 9, 13, 15, 16), tuple(range(1, 17)))
VARIANTS = [{"p": 7}, {"p": 11}, {"p": 13}]


def solve(p=17):
    n = p - 1
    return tuple(tuple(x for x in range(1, p) if pow(x, d, p) == 1) for d in range(1, n + 1) if n % d == 0)


def check(p=17):
    subs = set()
    for g in range(1, p):
        S, x = set(), 1
        while x not in S:
            S.add(x)
            x = x * g % p
        subs.add(tuple(sorted(S)))
    return tuple(sorted(subs, key=lambda s: (len(s), s)))
