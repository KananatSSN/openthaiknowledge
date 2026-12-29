"""ข้อ 8 — All pairwise overlaps are the triple overlap k: 30 − 2k = 24 gives k = 3, and 2(10 − 3) = 14.

n(A) = n(B) = n(C) = n, n(U) = u, and ``out`` lie outside all three. ``check`` builds the sets."""

PARAMS = {'n': 10, 'u': 30, 'out': 6}
ANSWER = 14
VARIANTS = [{'n': 12, 'u': 36, 'out': 8}, {'n': 9, 'out': 9}, {'n': 10, 'u': 40, 'out': 10}]


def solve(n=10, u=30, out=6):
    k = (3 * n - (u - out)) // 2
    return 2 * (n - k)


def check(n=10, u=30, out=6):
    for k in range(n + 1):
        core = {('all', i) for i in range(k)}
        A, B, C = ({(name, i) for i in range(n - k)} | core for name in 'ABC')
        if len(A | B | C) == u - out:
            return len((A | B) - C)
