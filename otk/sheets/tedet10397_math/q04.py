"""ข้อ 4 — 47 · 20 + 22.

``check`` divides all numbers; r is the remainder."""
PARAMS = {'r': 22}
ANSWER = 962
VARIANTS = [{'r': 12}]


def solve(r=22):
    return 47 * 20 + r


def check(r=22):
    return next(n for n in range(1, 1000) if divmod(n, 47) == (20, r))

