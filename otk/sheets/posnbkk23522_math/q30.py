"""ข้อ 30 — each blank square may or may not hold a house; of the fillings that give A 5, B and C 4, D 3 and G 2 neighbours, the most
neighbours E and F can have together is 7.

The answer is the maximum x + y. ``solve`` tries every filling of the blanks; ``check`` does the same with a neighbour table built
once."""

PARAMS = {'need': (('A', 5), ('B', 4), ('C', 4), ('D', 3), ('G', 2))}
ANSWER = 7
VARIANTS = [{'need': (('A', 5), ('B', 4), ('C', 4))}, {'need': (('A', 4), ('G', 1))}, {'need': (('D', 3), ('G', 2))}]
NOTE = 'Blank squares are read as possibly holding a house; squares marked ว่าง hold none.'


def solve(need=(('A', 5), ('B', 4), ('C', 4), ('D', 3), ('G', 2))):
    from itertools import product
    G = ("VHHH.", "VA.B.", "HC.D.", "H..H.", "E..F.", "..G..")
    cells = [(r, c) for r in range(6) for c in range(5)]
    blanks = [p for p in cells if G[p[0]][p[1]] == "."]
    fixed = {p for p in cells if G[p[0]][p[1]] not in "V."}
    pos = {G[r][c]: (r, c) for r, c in cells if G[r][c] in "ABCDEFG"}
    best = None
    for bits in product((0, 1), repeat=len(blanks)):
        house = fixed | {b for b, x in zip(blanks, bits) if x}
        nb = lambda p: sum(1 for q in house if q != p and abs(q[0] - p[0]) <= 1 and abs(q[1] - p[1]) <= 1)
        if all(nb(pos[k]) == v for k, v in need):
            s = nb(pos["E"]) + nb(pos["F"])
            best = s if best is None else max(best, s)
    return best


def check(need=(('A', 5), ('B', 4), ('C', 4), ('D', 3), ('G', 2))):
    G = ("VHHH.", "VA.B.", "HC.D.", "H..H.", "E..F.", "..G..")
    cells = [(r, c) for r in range(6) for c in range(5)]
    idx = {p: i for i, p in enumerate(cells)}
    adj = {p: [idx[q] for q in cells if q != p and abs(q[0] - p[0]) <= 1 and abs(q[1] - p[1]) <= 1] for p in cells}
    blanks = [idx[p] for p in cells if G[p[0]][p[1]] == "."]
    base = 0
    for p in cells:
        if G[p[0]][p[1]] not in "V.":
            base |= 1 << idx[p]
    pos = {G[r][c]: (r, c) for r, c in cells if G[r][c] in "ABCDEFG"}
    best = None
    for mask in range(1 << len(blanks)):
        h = base
        for j, b in enumerate(blanks):
            if mask >> j & 1:
                h |= 1 << b
        cnt = lambda p: sum(h >> q & 1 for q in adj[p])
        if all(cnt(pos[k]) == v for k, v in need):
            s = cnt(pos["E"]) + cnt(pos["F"])
            best = s if best is None else max(best, s)
    return best
