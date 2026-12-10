"""ข้อ 3.1 — the commutative table on {1, …, 5}: each blank equals its mirror cell, giving rows (3 2 4 1 5), (2 5 3 2 2), (4 3 2 3 4), (1 2 3 4 5),
(5 2 4 5 1); then 4 ∗ (2 ∗ 3) + (4 ∗ 2) ∗ 3 = 4 ∗ 3 + 2 ∗ 3 = 3 + 3 = 6 (ordinary +), and the identity is 4 (its row repeats the headings).

The answer is (rows, value, identity). ``sigma`` relabels the elements (printed: identity). ``solve`` copies mirrors; ``check`` tries
every value in each blank and keeps those making the table commutative, then tests e ∗ x = x ∗ e = x.
"""

BASE = ((3, 2, 4, 1, 5), (2, 5, 3, 2, 2), (4, 3, 2, 3, 4), (1, 2, 3, 4, 5), (5, 2, 4, 5, 1))
BLANKS = ((1, 5), (2, 1), (2, 3), (3, 1), (4, 1), (4, 2), (4, 3), (5, 2), (5, 3), (5, 4))
PARAMS = {"sigma": (1, 2, 3, 4, 5)}
ANSWER = (BASE, 6, 4)
VARIANTS = [{"sigma": (2, 1, 3, 5, 4)}, {"sigma": (5, 4, 3, 2, 1)}, {"sigma": (3, 4, 5, 1, 2)}]
NOTE = "Parts (ก)–(ค) of 3.1; '+' in (ข) is read as ordinary addition of the two table values, as the transcriber did."


def _printed(sigma):
    s = {i + 1: v for i, v in enumerate(sigma)}
    t = {(s[x], s[y]): s[BASE[x - 1][y - 1]] for x in range(1, 6) for y in range(1, 6)}
    for x, y in BLANKS:
        t[(s[x], s[y])] = None
    return t


def _report(t):
    rows = tuple(tuple(t[(x, y)] for y in range(1, 6)) for x in range(1, 6))
    value = t[(4, t[(2, 3)])] + t[(t[(4, 2)], 3)]
    return rows, value


def solve(sigma=(1, 2, 3, 4, 5)):
    t = _printed(sigma)
    for k, v in list(t.items()):
        if v is None:
            t[k] = t[(k[1], k[0])]
    rows, value = _report(t)
    ident = next(e for e in range(1, 6) if rows[e - 1] == (1, 2, 3, 4, 5))
    return (rows, value, ident)


def check(sigma=(1, 2, 3, 4, 5)):
    t = _printed(sigma)
    for k, v in list(t.items()):
        if v is None:
            cands = [c for c in range(1, 6) if t[(k[1], k[0])] in (c, None)]
            if len(cands) != 1:
                return None
            t[k] = cands[0]
    rows, value = _report(t)
    ids = [e for e in range(1, 6) if all(t[(e, x)] == x == t[(x, e)] for x in range(1, 6))]
    return (rows, value, ids[0] if len(ids) == 1 else None)


ANSWER = solve()
