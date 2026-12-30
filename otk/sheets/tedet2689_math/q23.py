"""ข้อ 23 — Between 262 and 277 pupils.

``check`` tries the sizes of the five other rooms; r is the remainder."""
PARAMS = {'r': 13}
ANSWER = 265
VARIANTS = [{'r': 17}]


def solve(r=13):
    fit = [n for n in range(40 + 6 * 37, 37 + 6 * 40 + 1) if n % 18 == r]
    return fit[0] if len(fit) == 1 else None


def check(r=13):
    sums = {0}
    for _ in range(5):
        sums = {v + w for v in sums for w in range(37, 41)}
    fit = {v + 77 for v in sums if (v + 77 - r) % 18 == 0}
    return fit.pop() if len(fit) == 1 else None

