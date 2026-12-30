"""ข้อ 19 — Everybody loses to James or White, so one of these two wins at least 4 games; the champion who loses to the other champion has at most 5 wins. The answer is the pair (wins, losses).

``check`` goes through the possible tournaments; n is the 8 players."""
from itertools import combinations, combinations_with_replacement, product

PARAMS = {'n': 8}
ANSWER = (5, 2)
VARIANTS = [{'n': 7}]


def solve(n=8):
    best, other = n - 3, n // 2              # most wins of a champion, least wins of James or White
    return (best, n - 1 - best) if best == other + 1 else None


def check(n=8):
    m = n - 4                                # the players besides Alan, Aiden, James and White
    pairs = list(combinations(range(m), 2))
    scores = set()
    for t in product((0, 1), repeat=len(pairs)):
        s = [0] * m
        for (i, j), r in zip(pairs, t):
            s[i if r else j] += 1
        scores.add(tuple(s))
    # r = who of A, E, J, W beats the player; nobody beats both J and W
    kinds = [r for r in product((0, 1), repeat=4) if r[2] or r[3]]
    out = set()
    for ae, aj, aw, ej, ew, jw in product((0, 1), repeat=6):
        if aj and aw or ej and ew:
            continue
        base = (ae + aj + aw, 1 - ae + ej + ew, 2 - aj - ej + jw, 2 - aw - ew + 1 - jw)
        for rest in combinations_with_replacement(kinds, m):
            w = [b + sum(r[i] for r in rest) for i, b in enumerate(base)]
            if w[0] != w[1] or max(w[2:]) >= w[0] or w[0] in out:
                continue
            if any(all(4 - sum(r) + x < w[0] for r, x in zip(rest, s)) for s in scores):
                out.add(w[0])
    w = out.pop()
    return (w, n - 1 - w) if not out else None

