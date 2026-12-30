"""ข้อ 16 — 24, 29, … and 23, 30, 37, 44.

``check`` makes the groups; r is the second remainder."""
PARAMS = {'r': 2}
ANSWER = 44
VARIANTS = [{'r': 1}]


def solve(r=2):
    return next(n for n in range(21, 51) if n % 5 == 4 and n % 7 == r)


def check(r=2):
    both = {5 * k + 4 for k in range(11)} & {7 * k + r for k in range(8)}
    return min(n for n in both if 20 < n <= 50)

