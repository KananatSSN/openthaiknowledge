"""Brute-force group tools for the Suan Sunandha abstract-algebra papers: Cayley tables of small groups, permutations, closures.

Permutations are tuples p with p[i] the image of i (0-based); ``compose(p, q)`` applies q first, then p.
"""

from itertools import combinations, permutations


def tables(n, diag=None):
    """Every Cayley table on 0..n−1 with identity 0 that is a Latin square and associative (each group of order n, labelled
    in every way that keeps 0 as the identity). ``diag`` fixes x∗x for x ≠ 0. Practical for n ≤ 6."""
    T = [[None] * n for _ in range(n)]
    for i in range(n):
        T[0][i] = T[i][0] = i
    cells = [(i, j) for i in range(1, n) for j in range(1, n)]
    out = []

    def rec(k):
        if k == len(cells):
            if all(T[T[a][b]][c] == T[a][T[b][c]] for a in range(n) for b in range(n) for c in range(n)):
                out.append(tuple(tuple(r) for r in T))
            return
        i, j = cells[k]
        for v in ([diag] if diag is not None and i == j else range(n)):
            if all(T[i][c] != v for c in range(j)) and all(T[r][j] != v for r in range(i)):
                T[i][j] = v
                rec(k + 1)
        T[i][j] = None

    rec(0)
    return out


def power(T, x, k, e=0):
    out = e
    for _ in range(k):
        out = T[out][x]
    return out


def order(T, x, e=0):
    k, y = 1, x
    while y != e:
        y, k = T[y][x], k + 1
    return k


def closed_subsets(T):
    """Every subgroup of the table's group, as frozensets (brute force over subsets; n ≤ 8)."""
    n = len(T)
    out = []
    for size in range(1, n + 1):
        for S in combinations(range(n), size):
            s = set(S)
            if 0 in s and all(T[a][b] in s for a in s for b in s):
                out.append(frozenset(s))
    return out


def compose(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inverse(p):
    out = [0] * len(p)
    for i, v in enumerate(p):
        out[v] = i
    return tuple(out)


def cycle(n, *pts):
    """The cycle (pts…) in S_n, points 1-based as printed."""
    p = list(range(n))
    for a, b in zip(pts, pts[1:] + pts[:1]):
        p[a - 1] = b - 1
    return tuple(p)


def closure(gens, n):
    ident = tuple(range(n))
    group, frontier = {ident}, [ident]
    while frontier:
        new = []
        for g in frontier:
            for h in gens:
                x = compose(g, h)
                if x not in group:
                    group.add(x)
                    new.append(x)
        frontier = new
    return frozenset(group)


def symmetric(n):
    return [tuple(p) for p in permutations(range(n))]
