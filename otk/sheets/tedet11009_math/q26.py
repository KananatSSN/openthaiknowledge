"""ข้อ 26 — Exit 4 needs a car that drives north in its street, and nothing leads there with right turns only.

``check`` drives through a map made of the blocks of the figure; o lists the exits in the order of the options."""
PARAMS = {'o': (1, 2, 3, 4, 5)}
ANSWER = 4
VARIANTS = [{'o': (1, 4, 2, 3, 5)}]


def solve(o=(1, 2, 3, 4, 5)):
    # streets between crossings: north-south x = 2, 6, 10, 13, 15 and west-east y = 1 (south) to 6 (north)
    V = {2: (1, 2, 3, 5), 6: (2, 3, 5), 10: (0, 1, 2, 3), 11: (5, 6, 7), 13: (1, 2, 4, 5, 6), 15: (1, 2), 16: (4, 5, 6, 7)}
    H = {1: (2, 10, 13, 15), 2: (2, 6, 10, 13, 15), 3: (0, 2, 6, 10), 4: (13, 16, 18), 5: (0, 2, 6, 11, 13, 16), 6: (0, 11, 13, 16)}
    step = {}
    for x, ys in V.items():
        for a, b in zip(ys, ys[1:]):
            step[x, a, 0], step[x, b, 2] = (x, b), (x, a)
    for y, xs in H.items():
        for a, b in zip(xs, xs[1:]):
            step[a, y, 1], step[b, y, 3] = (b, y), (a, y)
    exits = {(0, 5): 1, (0, 6): 1, (0, 3): 2, (18, 4): 3, (16, 7): 4, (11, 7): 5}
    seen, todo = set(), [(10, 0, 0)]
    while todo:
        x, y, d = s = todo.pop()
        if s in seen:
            continue
        seen.add(s)
        for e in (d, (d + 1) % 4):
            if (x, y, e) in step and (y > 0 or e == 0):
                todo.append((*step[x, y, e], e))
    missing = {1, 2, 3, 4, 5} - {exits[x, y] for x, y, _ in seen if (x, y) in exits}
    return o.index(missing.pop()) + 1 if len(missing) == 1 else None


def check(o=(1, 2, 3, 4, 5)):
    # the figure as a map, one letter for each piece of street (.) or block (#)
    plan = ('######.###.##', '...........##', '.......#.#.##', '...........##', '##.#.###.#.##', '.......#.#.##', '##.#.#.#.#.##',
            '##.#.#.#.....', '##.#.#.#.####', '##.........##', '##.###.#.#.##', '##.........##', '######.######')
    move = ((-1, 0), (0, 1), (1, 0), (0, -1))
    seen, out = set(), set()
    cars = {(12, 6, 0)}
    while cars:
        seen |= cars
        new = set()
        for a, b, d in cars:
            for e in (d, (d + 1) % 4):
                u, v = a + move[e][0], b + move[e][1]
                if u < 0:
                    out.add(5 if v == 6 else 4)
                elif v < 0:
                    out.add(1 if u < 4 else 2)
                elif v > 12:
                    out.add(3)
                elif u < 13 and plan[u][v] == '.':
                    new.add((u, v, e))
        cars = new - seen
    missing = {1, 2, 3, 4, 5} - out
    return o.index(missing.pop()) + 1 if len(missing) == 1 else None

