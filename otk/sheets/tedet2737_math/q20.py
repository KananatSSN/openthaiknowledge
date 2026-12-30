"""ข้อ 20 — The strip closes round both dice, so A belongs to 5, 2 and the two upper faces 1 and 6.

``check`` folds the strip with coordinates; d lists the lower faces."""
PARAMS = {'d': (6, 1)}
ANSWER = 14
VARIANTS = [{'d': (6, 6)}]


def solve(d=(6, 1)):
    return (7 - 2) + 2 + sum(7 - x for x in d)


def check(d=(6, 1)):
    rim = [(1, 0), (2, 0), (2, 1), (1, 1), (0, 1), (0, 0)]          # upper edge, walked along the strip
    strip = [2, 3, 7 - 2, 2, 3, 7 - 2]
    faces = [({rim[k], rim[(k + 1) % 6]}, strip[k]) for k in range(6)]
    for x, low in ((1, d[0]), (0, d[1])):       # the first die lies at the end x = 2
        faces.append(({(x, 0), (x + 1, 0), (x, 1), (x + 1, 1)}, 7 - low))
    a = rim[0]
    return sum(v for corners, v in faces if a in corners)

