"""ข้อ 20 — Two places continue the stairs at the ends and two lie beside the middle.

``check`` tests the new square against the list of all nets; s lists the squares by row and column."""
PARAMS = {'s': ((0, 0), (0, 1), (1, 1), (1, 2), (2, 2))}
ANSWER = 4
VARIANTS = [{'s': ((0, 0), (0, 1), (0, 2), (1, 2), (2, 2))}]


STEP = ((0, 1), (1, 0), (0, -1), (-1, 0))


def solve(s=((0, 0), (0, 1), (1, 1), (1, 2), (2, 2))):
    places = {(r + a, c + b) for r, c in s for a, b in STEP} - set(s)
    count = 0
    for p in places:
        cells = {*s, p}
        side = {}
        todo = [(p, (0, 0, -1), (1, 0, 0), (0, 1, 0))]                    # square, outward, right and down
        while todo:
            q, out, right, down = todo.pop()
            side[q] = out
            minus = lambda v: tuple(-x for x in v)
            for (a, b), new in zip(STEP, ((right, minus(out), down), (down, right, minus(out)), (minus(right), out, down), (minus(down), right, out))):
                t = (q[0] + a, q[1] + b)
                if t in cells and t not in side:
                    todo.append((t, *new))
        count += len(set(side.values())) == 6
    return count


def check(s=((0, 0), (0, 1), (1, 1), (1, 2), (2, 2))):
    def shape(cells):
        best = []
        for k in range(8):
            c = [(r, -x) if k & 1 else (r, x) for r, x in cells]
            c = [(-r, x) if k & 2 else (r, x) for r, x in c]
            c = [(x, r) if k & 4 else (r, x) for r, x in c]
            top, left = min(r for r, _ in c), min(x for _, x in c)
            best.append(tuple(sorted((r - top, x - left) for r, x in c)))
        return min(best)
    nets = [[(1, k) for k in range(4)] + [(0, a), (2, b)] for a in range(4) for b in range(4)]
    nets += [[(0, a), (1, 0), (1, 1), (1, 2), (2, 2), (2, 3)] for a in range(3)]
    nets += [[(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)], [(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)]]
    nets = {shape(x) for x in nets}
    assert len(nets) == 11
    places = {(r + a, c + b) for r, c in s for a, b in STEP} - set(s)
    return sum(shape([*s, p]) in nets for p in places)

