"""ข้อ 50 — The children are 18, 19, 20 and 21; the third-born is 19.

Read as the third in the rising list, as in the paper's example, it would be 20, also an option; the
order of birth is taken here. ``check`` searches the ages."""

PARAMS = {'total': 78}
ANSWER = 19
VARIANTS = [{'total': 62}, {'total': 46}, {'total': 90}]


def solve(total=78):
    youngest = (total - 6) // 4
    return youngest + 1


def check(total=78):
    ages = next([n + 3, n + 2, n + 1, n] for n in range(1, total) if 4 * n + 6 == total)    # by birth
    return ages[2]
