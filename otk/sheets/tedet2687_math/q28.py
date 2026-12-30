"""ข้อ 28 — 27 minutes: 14 + 27.

``check`` lengthens the ways minute by minute; g is the target in the top row."""
PARAMS = {'g': 3}
ANSWER = 41
VARIANTS = [{'g': 4}]


# the map: rows 0 to 3 from the top, columns 0 to 4; three-minute roads unless listed, and the one-way roads
SLOW = {((1, 1), (1, 2)): 6, ((2, 0), (2, 1)): 6, ((3, 1), (3, 2)): 6, ((3, 2), (3, 3)): 6, ((3, 3), (3, 4)): 6,
        ((0, 1), (1, 1)): 10, ((0, 3), (1, 3)): 10, ((1, 2), (2, 2)): 10}
CLOSED = {((0, 1), (0, 0)), ((0, 1), (0, 2)), ((1, 2), (0, 2)), ((2, 1), (2, 2)), ((3, 4), (2, 4))}


def roads():
    out = {}
    for r in range(4):
        for c in range(5):
            for s, d in ((r, c + 1), (r + 1, c)):
                if s < 4 and d < 5:
                    for a, b in (((r, c), (s, d)), ((s, d), (r, c))):
                        if (a, b) not in CLOSED:
                            out[a, b] = SLOW.get(((r, c), (s, d)), 3)
    return out


def solve(g=3):
    time = {(3, 0): 0}
    way = roads()
    for _ in range(20):
        for (a, b), t in way.items():
            if a in time and time[a] + t < time.get(b, 999):
                time[b] = time[a] + t
    return 14 + time[0, g]


def check(g=3):
    arrive, seen, now, way = {0: {(3, 0)}}, set(), 0, roads()
    while (0, g) not in seen:
        for x in arrive.pop(now, set()) - seen:
            seen.add(x)
            for (a, b), t in way.items():
                if a == x:
                    arrive.setdefault(now + t, set()).add(b)
        now += 1
    return 14 + now - 1

