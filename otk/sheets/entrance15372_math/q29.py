"""ข้อ 29 — a + b = 80, so the new sum is 555.

``check`` tries every a and b that keep the order, the mode and the median."""
PARAMS = {'median': 40}
ANSWER = 55.5
VARIANTS = [{'median': 45}, {'median': 38}]


def solve(median=40):
    return (11 + 22 + 33 + 34 + 2 * median + 11 + 67 + 68 + 99 + 130) / 10


def check(median=40):
    out = set()
    for a in range(30, 61):
        for b in range(a, 61):
            d = [10, 20, 30, 30, a, b, 60, 60, 90, 120]
            top = max(map(d.count, d))
            if a + b == 2 * median and [v for v in sorted(set(d)) if d.count(v) == top] in ([30], [30, 60]):
                out.add(sum((11, 22, 33, 34, a + 5, b + 6, 67, 68, 99, 130)) / 10)
    v, = out
    return v
