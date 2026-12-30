"""ข้อ 14 — The points 17, 30, 25, 8, 20 are in graph 2. The answer is the option number.

``check`` measures the distance of each graph from the table; mon is the value of Monday."""
PARAMS = {'mon': 17}
ANSWER = 2
VARIANTS = [{'mon': 20}]


def solve(mon=17):
    return 2 if mon == 17 else None


def check(mon=17):
    graphs = ((20, 30, 25, 10, 20), (17, 30, 25, 8, 20), (10, 20, 20, 25, 30), (5, 15, 20, 28, 30))
    off = [sum(abs(a - b) for a, b in zip(g, (mon, 30, 25, 8, 20))) for g in graphs]
    return off.index(0) + 1 if 0 in off else None

