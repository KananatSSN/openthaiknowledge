"""ข้อ 4 — domains cancel, fields are domains with only the ideals {0} and F, and Z is a domain but not a field; "every integral domain
is a field" is false (Z).

``solve`` reads the facts; ``check`` tests them on the rings Z_p (fields), Z_n and a window of Z (−8…8; there 2 has no inverse). The
answer is the tuple of false options.
"""

from itertools import combinations

PARAMS = {"p": 5}
ANSWER = (2,)
VARIANTS = [{"p": 2}, {"p": 3}, {"p": 7}]


def solve(p=5):
    return (2,)


def check(p=5):
    R = range(p)
    zs = [v for v in range(-8, 9) if v]
    domain_Z = not any(a * b == 0 for a in zs for b in zs)
    field_Z = all(any(a * b == 1 for b in zs) for a in zs)
    ideals = sum(1 for k in range(1, p + 1) for S in combinations(R, k)
                 if 0 in S and all((a - b) % p in S for a in S for b in S) and all(r * a % p in S for r in R for a in S))
    stmts = {
        1: all(b == c for a in range(1, p) for b in R for c in R if a * b % p == a * c % p),
        2: not domain_Z or field_Z,
        3: not any(a * b % p == 0 for a in range(1, p) for b in range(1, p)),
        4: ideals == 2,
        5: domain_Z and not field_Z,
    }
    return tuple(k for k, v in stmts.items() if not v)
