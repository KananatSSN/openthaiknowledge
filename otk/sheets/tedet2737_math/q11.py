"""ข้อ 11 — The remaining 50 g can be made up in 12 ways.

``check`` fills up a table; w is the weight."""
PARAMS = {'w': 130}
ANSWER = 12
VARIANTS = [{'w': 120}]


def solve(w=130):
    return sum(5 * a + 10 * b + 25 * c + 40 * d == w for a in range(1, w // 5 + 1) for b in range(1, w // 10 + 1) for c in range(1, w // 25 + 1) for d in range(1, w // 40 + 1))


def check(w=130):
    ways = [1] + [0] * (w - 80)
    for m in (5, 10, 25, 40):
        for k in range(m, w - 80 + 1):
            ways[k] += ways[k - m]
    return ways[w - 80]

