"""ข้อ 27 — 2,400 m take 160 minutes, and there are three stops on the way.

``check`` drives 300 m at a time; s is the length of a stop."""
PARAMS = {'s': 3}
ANSWER = 169
VARIANTS = [{'s': 5}]


def solve(s=3):
    way = 8 * 300
    return way * 4 // 60 + s * (way // 600 - 1)


def check(s=3):
    # shortest way on the map without the missing corners
    nodes = {(x, y) for x in range(5) for y in range(5)} - {(4, 0), (0, 4), (1, 4)}
    far, todo = {(0, 0): 0}, [(0, 0)]
    for x, y in todo:
        for p in ((x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)):
            if p in nodes and p not in far:
                far[p] = far[x, y] + 1
                todo.append(p)
    minutes = 0
    for k in range(1, far[4, 4] + 1):
        minutes += 20
        if k % 2 == 0 and k < far[4, 4]:
            minutes += s
    return minutes

