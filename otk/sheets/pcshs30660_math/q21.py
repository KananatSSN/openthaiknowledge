"""ข้อ 2.6 — the only completion is H M A T / A T M H / M H T A / T A H M; the shaded cells hold H, T, M, H, T, T, M: 74.

The answer is the shaded sum. ``given`` holds the printed letters (None for blanks); ``shade`` the shaded cells. ``solve`` uses
backtracking; ``check`` tries every Latin row arrangement."""

PARAMS = {'given': ((None, None, 'A', 'T'), (None, None, None, 'H'), ('M', None, None, None), (None, 'A', None, None)), 'shade': ((0, 0), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0), (3, 3)), 'val': (('M', 18), ('A', 11), ('T', 8), ('H', 7))}
ANSWER = 74
VARIANTS = [{'val': (('M', 1), ('A', 2), ('T', 3), ('H', 4))}, {'shade': ((0, 0), (0, 1), (3, 3))}, {'val': (('M', 5), ('A', 9), ('T', 2), ('H', 7))}]


def solve(given=((None, None, 'A', 'T'), (None, None, None, 'H'), ('M', None, None, None), (None, 'A', None, None)), shade=((0, 0), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0), (3, 3)), val=(('M', 18), ('A', 11), ('T', 8), ('H', 7))):
    L = "MATH"
    G = [list(r) for r in given]
    sols = []
    def bt(k):
        if k == 16:
            sols.append([r[:] for r in G])
            return
        i, j = divmod(k, 4)
        if G[i][j] is not None:
            bt(k + 1)
            return
        for ch in L:
            if ch not in G[i] and ch not in [G[r][j] for r in range(4)]:
                G[i][j] = ch
                bt(k + 1)
                G[i][j] = None
    bt(0)
    vals = dict(val)
    out = {sum(vals[s[i][j]] for i, j in shade) for s in sols}
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(given=((None, None, 'A', 'T'), (None, None, None, 'H'), ('M', None, None, None), (None, 'A', None, None)), shade=((0, 0), (1, 1), (1, 2), (2, 1), (2, 2), (3, 0), (3, 3)), val=(('M', 18), ('A', 11), ('T', 8), ('H', 7))):
    from itertools import permutations, product
    rows = [p for p in permutations("MATH")]
    vals = dict(val)
    out = set()
    for g in product(rows, repeat=4):
        if any(len({g[i][j] for i in range(4)}) < 4 for j in range(4)):
            continue
        if all(given[i][j] in (None, g[i][j]) for i in range(4) for j in range(4)):
            out.add(sum(vals[g[i][j]] for i, j in shade))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
