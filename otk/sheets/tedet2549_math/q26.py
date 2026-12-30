"""ข้อ 26 — B has 4 + 2 + 4 = 10 points. The answer is the option number.

``check`` measures the distances on the map; o lists the squares as (row, column, slope)."""
PARAMS = {'o': ((1, 2, 2), (3, 3, 2), (3, 1, 4), (4, 2, 4), (5, 3, 5))}
ANSWER = 2
VARIANTS = [{'o': ((3, 3, 2), (1, 2, 2), (3, 1, 4), (4, 2, 4), (5, 3, 5))}]


def solve(o=((1, 2, 2), (3, 3, 2), (3, 1, 4), (4, 2, 4), (5, 3, 5))):
    score = []
    for row, col, slope in o:
        road, river = 450 - 100 * col, abs(100 * row - 150)
        score.append((1 if road < 100 else 4 if road < 200 else 2) + (0 if river < 100 else 2 if river < 300 else 4) + (4 if slope < 3 else 2 if slope < 5 else 1))
    return score.index(max(score)) + 1


def check(o=((1, 2, 2), (3, 3, 2), (3, 1, 4), (4, 2, 4), (5, 3, 5))):
    road = {1: 2, 2: 2, 3: 4, 4: 1}              # points by columns left of the road
    river = {1: 0, 2: 0, 3: 2, 4: 2, 5: 4}
    steep = {0: 4, 1: 4, 2: 4, 3: 2, 4: 2, 5: 1}
    points = [road[c] + river[r] + steep[s] for r, c, s in o]
    top = sorted(points)[-1]
    return [k for k, p in enumerate(points, 1) if p == top][0] if points.count(top) == 1 else None

