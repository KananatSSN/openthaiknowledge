"""ข้อ 1.16 — the route is 4 + 3 + 3 + 5 + 2 + 2 + 2 + 2 + 3 + 3 = 29 squares of 400 m: 11600 m, 58 minutes at 200 m a minute.

The answer is (metres, minutes). ``moves`` lists the route's legs in squares. ``check`` walks the route on the grid."""

from fractions import Fraction

PARAMS = {'moves': ((0, 4), (-3, 0), (0, -3), (-5, 0), (0, 2), (2, 0), (0, 2), (2, 0), (0, 3), (-3, 0)), 'scale': 400, 'speed': 200}
ANSWER = (11600, 58)
VARIANTS = [{'speed': 400}, {'scale': 500}, {'moves': ((0, 4), (-3, 0), (0, -3), (-5, 0))}]
NOTE = 'The route is read from the map as the transcript describes it.'


def solve(moves=((0, 4), (-3, 0), (0, -3), (-5, 0), (0, 2), (2, 0), (0, 2), (2, 0), (0, 3), (-3, 0)), scale=400, speed=200):
    sq = sum(abs(dx) + abs(dy) for dx, dy in moves)
    m = sq * scale
    t = Fraction(m, speed)
    return (m, int(t) if t.denominator == 1 else float(t))


def check(moves=((0, 4), (-3, 0), (0, -3), (-5, 0), (0, 2), (2, 0), (0, 2), (2, 0), (0, 3), (-3, 0)), scale=400, speed=200):
    x = y = 0
    dist = 0
    for dx, dy in moves:
        for _ in range(abs(dx)):
            x += 1 if dx > 0 else -1
            dist += scale
        for _ in range(abs(dy)):
            y += 1 if dy > 0 else -1
            dist += scale
    t = dist / speed
    return (dist, int(t) if t == int(t) else t)
