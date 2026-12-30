"""ข้อ 26 — Between 243 and 255 pupils.

``check`` tries the sizes of the four other rooms; r is the number in the last row."""
PARAMS = {'r': 11}
ANSWER = 251
VARIANTS = [{'r': 4}]


def solve(r=11):
    fit = [n for n in range(43 + 5 * 40, 40 + 5 * 43 + 1) if n % 20 == r]
    return fit[0] if len(fit) == 1 else None


def check(r=11):
    sums = {0}
    for _ in range(4):
        sums = {v + w for v in sums for w in range(40, 44)}
    fit = {v + 40 + 43 for v in sums if (v + 83 - r) % 20 == 0}
    return fit.pop() if len(fit) == 1 else None

