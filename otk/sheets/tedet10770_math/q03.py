"""ข้อ 3 — Six rectangles and two hexagons.

``check`` walks step by step; g lists the rooms, R a rectangle and H a hexagon."""
PARAMS = {'g': ('8RRR', 'RHRH', '74RH', '38RH')}
ANSWER = 4
VARIANTS = [{'g': ('8RRR', 'RHRR', '74RH', '38R5')}]


def solve(g=('8RRR', 'RHRH', '74RH', '38RH')):
    exits = set()


    def walk(r, c, way):
        way = [*way, (r, c)]
        kinds = [g[a][b] for a, b in way]
        if set(kinds) - {'R', 'H'} or kinds.count('R') > 6 or kinds.count('H') > 2:
            return
        if len(way) == 8 and c == 3:
            exits.add(r + 1)
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < 4 and 0 <= b < 4 and (a, b) not in way:
                walk(a, b, way)


    walk(1, 0, [])
    assert len(exits) == 1
    return exits.pop()


def check(g=('8RRR', 'RHRH', '74RH', '38RH')):
    rooms = {(r, c): g[r][c] for r in range(4) for c in range(4) if g[r][c] in 'RH'}
    ways = [((1, 0),)]
    for _ in range(7):
        ways = [(*w, p) for w in ways for p in rooms if p not in w and abs(p[0] - w[-1][0]) + abs(p[1] - w[-1][1]) == 1]
    ends = {w[-1][0] + 1 for w in ways if w[-1][1] == 3 and sum(rooms[p] == 'H' for p in w) == 2}
    return ends.pop() if len(ends) == 1 else None

