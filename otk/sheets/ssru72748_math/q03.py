"""ข้อ 3 — a field F is a commutative ring with 1, an integral domain, with only the ideals {0} and F; "every element is a unit" fails for 0.

``solve`` reads the definitions; ``check`` tests each statement in Z_p by brute force (ideals as subsets closed under + and under
multiplication by F). The answer is the tuple of false options.
"""

from itertools import combinations

PARAMS = {"p": 5}
ANSWER = (1,)
VARIANTS = [{"p": 2}, {"p": 3}, {"p": 7}]


def solve(p=5):
    return (1,)


def check(p=5):
    R = range(p)
    ideals = 0
    for size in range(1, p + 1):
        for S in combinations(R, size):
            s = set(S)
            if 0 in s and all((a - b) % p in s for a in s for b in s) and all(r * a % p in s for r in R for a in s):
                ideals += 1
    stmts = {
        1: all(any(a * b % p == 1 for b in R) for a in R),
        2: all(a * 1 % p == a for a in R),
        3: all(a * b % p == b * a % p for a in R for b in R),
        4: not any(a * b % p == 0 for a in range(1, p) for b in range(1, p)),
        5: ideals == 2,
    }
    return tuple(i for i, v in stmts.items() if not v)
