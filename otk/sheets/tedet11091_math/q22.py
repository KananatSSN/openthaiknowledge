"""ข้อ 22 — 4 black and 5 white boxes are hidden.

``check`` looks along the line of sight at many points; b is the number of marbles in a black box, h lists the heights from the back row to the front."""
PARAMS = {'b': 27, 'h': [(4, 3, 2, 2, 1, 1, 1), (2, 2, 2, 1), (2, 1), (2,)]}
ANSWER = 13
VARIANTS = [{'b': 30, 'h': [(4, 3, 2, 2, 1, 1, 1), (2, 2, 2, 1), (2, 1), (2,)]}]


def solve(b=27, h=[(4, 3, 2, 2, 1, 1, 1), (2, 2, 2, 1), (2, 1), (2,)]):
    box = {(x, y, z) for y, row in enumerate(h) for x, n in enumerate(row) for z in range(n)}
    hidden = [c for c in box if (c[0] + 1, c[1], c[2]) in box and (c[0], c[1] + 1, c[2]) in box and (c[0], c[1], c[2] + 1) in box]
    # the highest box, at (0, 0, 3), is black
    black = sum(sum(c) % 2 for c in hidden)
    return abs(black * b - (len(hidden) - black) * 19)


def check(b=27, h=[(4, 3, 2, 2, 1, 1, 1), (2, 2, 2, 1), (2, 1), (2,)]):
    box = {(x, y, z) for y, row in enumerate(h) for x, n in enumerate(row) for z in range(n)}
    steps = (0.13, 0.37, 0.61, 0.87)


    def seen(x, y, z):
        for u in steps:
            for v in steps:
                for p in ((x + 1, y + u, z + v), (x + u, y + 1, z + v), (x + u, y + v, z + 1)):
                    # towards the eye: right, forward and up
                    if all((int(p[0] + t / 3), int(p[1] + t), int(p[2] + t / 3)) not in box for t in (k / 40 + 0.001 for k in range(200))):
                        return True
        return False


    hidden = [c for c in box if not seen(*c)]
    marbles = {0: 0, 1: 0}
    for x, y, z in hidden:
        marbles[(x + y + z) % 2] += 1
    return abs(marbles[1] * b - marbles[0] * 19)

