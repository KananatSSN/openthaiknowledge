"""ข้อ 29 — Two doublings before the end.

``check`` follows the kefir week pair by week pair; w is the time until the jar is full."""
PARAMS = {'w': 12}
ANSWER = 8
VARIANTS = [{'w': 14}]


def solve(w=12):
    return w - 2 * 2


def check(w=12):
    size, sizes = 1, {}
    for t in range(0, w + 1, 2):
        sizes[t] = size
        size *= 2
    return next(t for t, x in sizes.items() if 4 * x == sizes[w])

