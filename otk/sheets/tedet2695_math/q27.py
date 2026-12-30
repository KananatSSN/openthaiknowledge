"""ข้อ 27 — 5 · 18 = 90 = 6 · 15.

``check`` lays the stars round both mirrors; s is the number on a side."""
PARAMS = {'s': 19}
ANSWER = 16
VARIANTS = [{'s': 13}]


def solve(s=19):
    return 5 * (s - 1) // 6 + 1


def check(s=19):
    stars = lambda corners, k: len({(c, i) if i < k - 1 else ((c + 1) % corners, 0) for c in range(corners) for i in range(k)})
    return next(k for k in range(2, 99) if stars(6, k) == stars(5, s))

