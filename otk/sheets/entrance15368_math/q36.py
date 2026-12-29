"""ข้อ 36 — Paasche weighs with 2542 amounts: 13,600 + 100x = 1.26 · 52,400.

``check`` tries hundredths of a baht."""
PARAMS = {'index': 126}
ANSWER = 524.24
VARIANTS = [{'index': 100}, {'index': 150}]


def solve(index=126):
    return (index * (20 * 500 + 8 * 300 + 100 * 400) / 100 - 20 * 500 - 8 * 450) / 100


def check(index=126):
    q, old = (20, 8, 100), (500, 300, 400)
    base = sum(a * b for a, b in zip(q, old))
    lo, hi = 0, 100000                          # x in satang
    while lo < hi:
        x = (lo + hi) // 2
        if 100 * (100 * (q[0] * 500 + q[1] * 450) + q[2] * x) < index * 100 * base:
            lo = x + 1
        else:
            hi = x
    return lo / 100
