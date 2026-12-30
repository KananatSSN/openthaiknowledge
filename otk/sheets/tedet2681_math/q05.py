"""ข้อ 5 — 64 − 16 − 4 − 4.

``check`` goes layer by layer; the holes are given as r (depth, height) on the right, f (column, height) in front and t (column, depth) on top."""
PARAMS = {'r': ((1, 1), (2, 1), (1, 2), (2, 2)), 'f': ((1, 1), (1, 2)), 't': ((2, 1), (2, 2))}
ANSWER = 40
VARIANTS = [{'t': ((2, 1), (2, 3))}]


def solve(r=((1, 1), (2, 1), (1, 2), (2, 2)), f=((1, 1), (1, 2)), t=((2, 1), (2, 2))):
    gone = {(x, y, z) for y, z in r for x in range(4)} | {(x, y, z) for x, z in f for y in range(4)} | {(x, y, z) for x, y in t for z in range(4)}
    return 4 ** 3 - len(gone)


def check(r=((1, 1), (2, 1), (1, 2), (2, 2)), f=((1, 1), (1, 2)), t=((2, 1), (2, 2))):
    count = 0
    for z in range(4):
        for y in range(4):
            for x in range(4):
                if (y, z) not in r and (x, z) not in f and (x, y) not in t:
                    count += 1
    return count

