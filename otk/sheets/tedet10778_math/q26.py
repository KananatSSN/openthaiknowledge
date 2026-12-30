"""ข้อ 26 — At most 18 + 12 + 17 = 47 of the 125 cubes are there.

``check`` fills each pile as high as both views allow; f lists the heights seen from the front."""
PARAMS = {'f': (4, 4, 5, 5, 1)}
ANSWER = 78
VARIANTS = [{'f': (4, 5, 5, 5, 1)}]


def solve(f=(4, 4, 5, 5, 1)):
    front = sum(f[:4])
    middle = sum(min(4, v) for v in f[1:4])
    back = sum(min(4, v) for v in f)
    return 125 - front - middle - back


def check(f=(4, 4, 5, 5, 1)):
    top = ('XXXXX', '.XXX.', 'XXXX.')             # back, middle, front
    side = (4, 4, 5)
    n = 0
    for x in range(5):
        for y in range(3):
            for z in range(5):
                n += top[y][x] == 'X' and z < side[y] and z < f[x]
    edge = max(5, max(f), len(top))
    return edge ** 3 - n

