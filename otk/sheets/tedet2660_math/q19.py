"""ข้อ 19 — A stone between the last two is needed: down, right up, right, down, left, down.

``check`` builds the walks as paths over the stones; s lists the stones."""
from itertools import combinations, product

PARAMS = {'s': ((2, 2), (2, 3), (2, 4), (4, 2), (4, 4))}
ANSWER = 1
VARIANTS = [{'s': ((2, 2), (4, 2))}]


def least(stones, start, goal, most=4):
    # fewest new stones so that one walk of jumps passes every stone once
    steps = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]

    def walk(at, left, new):
        if at == goal and not left:
            return True
        for a, b in steps:
            over, to = (at[0] + a, at[1] + b), (at[0] + 2 * a, at[1] + 2 * b)
            if not (0 < to[0] < 6 and 0 < to[1] < 6):
                continue
            if over in left:
                if walk(to, left - {over}, new):
                    return True
            elif new and over not in stones and walk(to, left, new - 1):
                return True
        return False
    return next((n for n in range(most) if walk(start, frozenset(stones), n)), None)


def solve(s=((2, 2), (2, 3), (2, 4), (4, 2), (4, 4))):
    return least(s, (1, 2), (5, 2))


def check(s=((2, 2), (2, 3), (2, 4), (4, 2), (4, 4))):
    # the dog stands on six places only; every stone joins places, and a walk needs even numbers at all inner places
    places = [(r, c) for r in (1, 3, 5) for c in (2, 4)]
    join = {}
    for p, r in combinations(places, 2):
        if max(abs(p[0] - r[0]), abs(p[1] - r[1])) == 2:
            join.setdefault(((p[0] + r[0]) // 2, (p[1] + r[1]) // 2), []).append((p, r))
    free = [x for x in join if x not in s]
    for n in range(len(free) + 1):
        for extra in combinations(free, n):
            for way in product(*(join[x] for x in tuple(s) + extra)):
                degree = {p: sum(p in e for e in way) for p in places}
                if {p for p in places if degree[p] % 2} != {(1, 2), (5, 2)}:
                    continue
                seen = {(1, 2)}
                for _ in places:
                    seen |= {x for e in way if seen & set(e) for x in e}
                if all(p in seen for p in places if degree[p]):
                    return n
    return None

