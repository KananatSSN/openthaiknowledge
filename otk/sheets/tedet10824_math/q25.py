"""ข้อ 25 — The minus numbers add to 45, which needs at least 19 + 18 + 8.

``check`` finds the fewest signs by a table of sums; t is the 100."""
PARAMS = {'t': 100}
ANSWER = 3
VARIANTS = [{'t': 160}]


def solve(t=100):
    need, k = (190 - t) // 2, 0
    while sum(range(20 - k, 20)) < need:
        k += 1
    return k


def check(t=100):
    best = {0: 0}
    for v in range(1, 20):
        nxt = {}
        for s, c in best.items():
            for u, d in ((s + v, c), (s - v, c + 1)):
                nxt[u] = min(d, nxt.get(u, 99))
        best = nxt
    return best[t]

