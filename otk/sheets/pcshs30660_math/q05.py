"""ข้อ 1.5 — 2 touches 1, 3 and 5, so 4 or 6 faces it; 3 touches 1, 2, 4 and 5, so 6 faces 3 and 4 (orange) faces 2.

The answer is the number opposite ``face``. ``views`` are the seen (top, front, right) triples. ``solve`` eliminates neighbours;
``check`` tries every way to pair the faces into opposites."""

PARAMS = {'views': ((2, 1, 3), (3, 4, 5), (2, 3, 5)), 'face': 2}
ANSWER = 4
VARIANTS = [{'face': 3}, {'face': 1}, {'face': 5}]
NOTE = 'Colours follow the numbers: 4 is the orange face.'


def solve(views=((2, 1, 3), (3, 4, 5), (2, 3, 5)), face=2):
    adj = {f: set() for f in range(1, 7)}
    for v in views:
        for a in v:
            adj[a] |= set(v) - {a}
    opp = {}
    changed = True
    while changed:
        changed = False
        for f in range(1, 7):
            if f in opp:
                continue
            cand = set(range(1, 7)) - {f} - adj[f] - set(opp)
            if len(cand) == 1:
                g = cand.pop()
                opp[f], opp[g] = g, f
                changed = True
    return opp.get(face)


def check(views=((2, 1, 3), (3, 4, 5), (2, 3, 5)), face=2):
    faces = list(range(1, 7))
    def pairings(xs):
        if not xs:
            yield []
            return
        a = xs[0]
        for b in xs[1:]:
            rest = [x for x in xs if x not in (a, b)]
            for p in pairings(rest):
                yield [(a, b)] + p
    out = set()
    for p in pairings(faces):
        opp = {}
        for a, b in p:
            opp[a], opp[b] = b, a
        if all(opp[x] not in v for v in views for x in v):
            out.add(opp[face])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
