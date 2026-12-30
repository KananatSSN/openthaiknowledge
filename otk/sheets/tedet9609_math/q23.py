"""ข้อ 23 — The faces on the floor are 3, 2, 6, 4, 5 and 1.

``check`` turns the die with other names; m is the number of squares."""
PARAMS = {'m': 6}
ANSWER = 1
VARIANTS = [{'m': 5}]


def solve(m=6):
    top, front, right = 6, 3, 2
    for k in range(m):
        if k % 2 == 0:
            # forward: the front face goes down
            top, front = 7 - front, top
        else:
            top, right = 7 - right, top
    return 7 - top


def check(m=6):
    # floor, front, right, top, back, left
    d = [1, 3, 2, 6, 4, 5]
    for k in range(m):
        a, b, c, e, f, g = d
        d = [b, e, c, f, a, g] if k % 2 == 0 else [c, b, e, g, f, a]
    return d[0]

