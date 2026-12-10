"""ข้อ 23 — completing the 4 × 4 symbol square: A diamond, B pentagon, C pentagon, D triangle, E circle, F diamond, G triangle:
14 + 15 + 15 + 13 + 12 + 14 + 13 = 96.

The answer is the letters' sum. ``given`` uses o, t, d, p for the symbols and None for the letters. ``solve`` backtracks; ``check`` tries
every arrangement of rows."""

PARAMS = {'given': ((None, 't', 'o', None), ('o', None, None, 'd'), ('p', None, None, 't'), (None, 'd', 'p', 'o')), 'val': (('o', 12), ('t', 13), ('d', 14), ('p', 15))}
ANSWER = 96
VARIANTS = [{'val': (('o', 1), ('t', 2), ('d', 3), ('p', 4))}, {'val': (('o', 10), ('t', 20), ('d', 30), ('p', 40))}, {'val': (('o', 5), ('t', 3), ('d', 9), ('p', 1))}]


def solve(given=((None, 't', 'o', None), ('o', None, None, 'd'), ('p', None, None, 't'), (None, 'd', 'p', 'o')), val=(('o', 12), ('t', 13), ('d', 14), ('p', 15))):
    syms = [s for s, _ in val]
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
        for ch in syms:
            if ch not in G[i] and ch not in [G[r][j] for r in range(4)]:
                G[i][j] = ch
                bt(k + 1)
                G[i][j] = None
    bt(0)
    vals = dict(val)
    blanks = [(i, j) for i in range(4) for j in range(4) if given[i][j] is None]
    out = {sum(vals[s[i][j]] for i, j in blanks) for s in sols}
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(given=((None, 't', 'o', None), ('o', None, None, 'd'), ('p', None, None, 't'), (None, 'd', 'p', 'o')), val=(('o', 12), ('t', 13), ('d', 14), ('p', 15))):
    from itertools import permutations, product
    rows = list(permutations([s for s, _ in val]))
    vals = dict(val)
    out = set()
    for g in product(rows, repeat=4):
        if any(len({g[i][j] for i in range(4)}) < 4 for j in range(4)):
            continue
        if all(given[i][j] in (None, g[i][j]) for i in range(4) for j in range(4)):
            out.add(sum(vals[g[i][j]] for i in range(4) for j in range(4) if given[i][j] is None))
    return out.pop() if len(out) == 1 else tuple(sorted(out))
