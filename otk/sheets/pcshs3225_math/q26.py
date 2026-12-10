"""ข้อ 3.1 — 1 and 2 cross (2), 1 returns (1), 5 and 10 cross (10), 2 returns (2), 1 and 2 cross (2): 17 minutes, the lamp's limit.

The answer is the least total time. ``solve`` compares the two classic plans; ``check`` runs Dijkstra over every state."""

PARAMS = {'t': (1, 2, 5, 10)}
ANSWER = 17
VARIANTS = [{'t': (1, 2, 5, 8)}, {'t': (1, 5, 6, 10)}, {'t': (2, 3, 7, 9)}]


def solve(t=(1, 2, 5, 10)):
    a, b, c, d = sorted(t)
    return min(a + 3 * b + d, 2 * a + b + c + d)


def check(t=(1, 2, 5, 10)):
    import heapq
    from itertools import combinations
    n = len(t)
    start = (frozenset(range(n)), 0)                     # people on the near side, lamp side
    pq, seen = [(0, 0, start)], {}
    k = 0
    while pq:
        cost, _, (near, lamp) = heapq.heappop(pq)
        if not near:
            return cost
        if seen.get((near, lamp), 10 ** 9) <= cost:
            continue
        seen[(near, lamp)] = cost
        side = near if lamp == 0 else frozenset(range(n)) - near
        for size in (1, 2):
            for g in combinations(sorted(side), size):
                nn = near - set(g) if lamp == 0 else near | set(g)
                k += 1
                heapq.heappush(pq, (cost + max(t[i] for i in g), k, (frozenset(nn), 1 - lamp)))
    return None
