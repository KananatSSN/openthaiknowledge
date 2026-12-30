"""ข้อ 28 — BD and EC are 250 m together.

``check`` tries the places; s is the whole way."""
PARAMS = {'s': 790}
ANSWER = 70
VARIANTS = [{'s': 780}]


def solve(s=790):
    # D at 160, E at B + 180, F at C + 200: DB + EC = 340 − C
    back = s - 160 - 180 - 200
    c = 160 + 180 - back
    return 160 - c


def check(s=790):
    found = set()
    for b in range(10, 160, 10):
        for c in range(b + 10, 160, 10):
            e, f = b + 180, c + 200
            if 160 < e < f:
                way = [0, 160, b, e, c, f]
                if sum(max(x, y) - min(x, y) for x, y in zip(way, way[1:])) == s:
                    found.add(160 - c)
    return found.pop() if len(found) == 1 else None

