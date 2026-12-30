"""ข้อ 2 — The difference in Seoul is 12.6. The answer is the option number.

``check`` works in tenths and compares all pairs; s is the lowest temperature of Seoul in tenths."""
PARAMS = {'s': -87}
ANSWER = 2
VARIANTS = [{'s': -22}]


def solve(s=-87):
    d = [26.3 - 17.2, 3.9 - s / 10, 5.6 + 2.2, 21.5 - 10.2, 6.8 + 0.5]
    return d.index(max(d)) + 1


def check(s=-87):
    t = ((263, 172), (39, s), (56, -22), (-102, -215), (68, -5))
    return next(k for k, (a, b) in enumerate(t, 1) if all(a - b >= c - d for c, d in t))

