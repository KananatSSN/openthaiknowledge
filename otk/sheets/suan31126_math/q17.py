"""ข้อ 17 — rolling a cube over each net: net 3 (a row of three, two down from its end and one more to the side) puts two squares on
the same face, so it cannot fold into a cube.

The answer is the net that fails. Nets are cell lists read from the figure. ``solve`` rolls a die with named faces; ``check`` rolls with
rotation matrices."""

PARAMS = {'nets': (((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)), ((0, 1), (1, 1), (2, 1), (3, 1), (2, 0), (1, 2)), ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)))}
ANSWER = 3
VARIANTS = [{'nets': (((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)), ((0, 1), (1, 1), (2, 1), (3, 1), (2, 0), (1, 2)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)))}, {'nets': (((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)))}, {'nets': (((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)))}]
NOTE = 'The nets are read from the figure as the transcript describes them.'


def solve(nets=(((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)), ((0, 1), (1, 1), (2, 1), (3, 1), (2, 0), (1, 2)), ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)))):
    def folds(cells):
        cells = set(cells)
        start = min(cells)
        # die: faces under, top, north, south, east, west
        seen = {}
        def roll(c, die):
            if c in seen:
                return
            seen[c] = die["down"]
            x, y = c
            moves = {(1, 0): ("east", "west"), (-1, 0): ("west", "east"), (0, 1): ("south", "north"), (0, -1): ("north", "south")}
            for (dx, dy), (to, frm) in moves.items():
                n = (x + dx, y + dy)
                if n in cells and n not in seen:
                    d = dict(die)
                    d["down"], d[to], d["up"], d[frm] = die[to], die["up"], die[frm], die["down"]
                    roll(n, d)
        roll(start, {"down": 0, "up": 1, "north": 2, "south": 3, "east": 4, "west": 5})
        return len(set(seen.values())) == 6 and len(seen) == 6
    bad = [i + 1 for i, n in enumerate(nets) if not folds(n)]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(nets=(((0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1)), ((0, 1), (1, 1), (2, 1), (3, 1), (2, 0), (1, 2)), ((0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (3, 2)), ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)))):
    import numpy as np
    Rx = {1: np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]]), -1: np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0]])}
    Ry = {1: np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]]), -1: np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]])}
    def folds(cells):
        cells = set(cells)
        start = min(cells)
        orient = {start: np.eye(3, dtype=int)}
        stack = [start]
        while stack:
            c = stack.pop()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                n = (c[0] + dx, c[1] + dy)
                if n in cells and n not in orient:
                    R = Rx[dx] if dx else Ry[dy]
                    orient[n] = orient[c] @ R
                    stack.append(n)
        down = {tuple(int(v) for v in o @ np.array([0, 0, -1])) for o in orient.values()}
        return len(down) == 6
    bad = [i + 1 for i, n in enumerate(nets) if not folds(n)]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
