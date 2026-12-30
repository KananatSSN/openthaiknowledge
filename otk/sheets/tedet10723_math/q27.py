"""ข้อ 27 — Dylan has 7 and 8, together 15; five pupils have more.

``check`` ranks the pupils; m is the 7.8."""
PARAMS = {'m': 7.8}
ANSWER = 6
VARIANTS = [{'m': 8.0}]


def solve(m=7.8):
    total = round(10 * m) - 71 + 80 - 72
    return 1 + sum(s > total for s in (13, 13, 13, 16, 16, 14, 19, 19, 20))


def check(m=7.8):
    p = [(5, 8), (6, 7), (7, 6), (7, 9), (8, 8), (9, 5), (9, 10), (10, 9), (10, 10)]
    d = next((x, y) for x in range(11) for y in range(11) if abs(sum(a for a, b in p) + x - 10 * m) < 1e-9 and sum(b for a, b in p) + y == 80)
    order = sorted((a + b for a, b in p + [d]), reverse=True)
    return order.index(sum(d)) + 1

