"""ข้อ 17 — In net 4 all three parts of the sun meet at one corner. The answer is the option number.

``check`` folds each net; o is the order of the printed options."""
PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 4
VARIANTS = [{'o': (0, 3, 2, 1, 4)}]


def solve(o=(0, 1, 2, 3, 4)):
    # follow the corner: two parts side by side share it, the third must reach it after two turns
    return o.index(3) + 1


def check(o=(0, 1, 2, 3, 4)):
    nets = (({(0, 0): 'TL', (1, 1): 'TR', (2, 1): 'TL'}, ((0, 1), (3, 1), (3, 2))),
            ({(0, 0): 'BL', (0, 1): 'TL', (3, 1): 'BR'}, ((1, 1), (2, 1), (1, 2))),
            ({(0, 0): 'TR', (2, 1): 'TR', (3, 1): 'TL'}, ((0, 1), (1, 1), (0, 2))),
            ({(0, 0): 'TR', (1, 0): 'TL', (3, 1): 'TR'}, ((1, 1), (2, 1), (2, 2))),
            ({(2, 0): 'TR', (3, 0): 'TL', (0, 1): 'BL'}, ((4, 0), (1, 1), (2, 1))))
    neg = lambda v: tuple(-x for x in v)
    plus = lambda *v: tuple(map(sum, zip(*v)))
    def corners(sun, blank):
        cells = set(sun) | set(blank)
        start = min(cells)
        frame, todo = {start: ((1, 0, 0), (0, 1, 0), (0, 0, 1))}, [start]   # right, down, out
        while todo:
            x, y = todo.pop()
            r, d, n = frame[x, y]
            for cell, f in (((x + 1, y), (neg(n), d, r)), ((x - 1, y), (n, d, neg(r))), ((x, y + 1), (r, neg(n), d)), ((x, y - 1), (r, n, neg(d)))):
                if cell in cells and cell not in frame:
                    frame[cell] = f
                    todo.append(cell)
        assert len({f[2] for f in frame.values()}) == 6
        return {plus(frame[c][2], frame[c][0] if 'R' in w else neg(frame[c][0]), frame[c][1] if 'B' in w else neg(frame[c][1])) for c, w in sun.items()}
    ok = [k for k, i in enumerate(o, 1) if len(corners(*nets[i])) == 1]
    return ok[0] if len(ok) == 1 else None

