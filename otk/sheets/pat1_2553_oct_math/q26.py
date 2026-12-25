"""ข้อ 26 — a member of the union is counted at most twice unless it is in all three: 301 − 2·102 = 97.

``total`` and ``union`` are the 301 and 102. ``check`` tries the numbers of members counted once, twice and three times."""
PARAMS = {'total': 301, 'union': 102}
ANSWER = 97
VARIANTS = [{'total': 200}, {'union': 120}, {'total': 306}]


def solve(total, union):
    return max(0, total - 2 * union)


def check(total, union):
    return min(three for three in range(union + 1) for two in range(union + 1 - three)
               if 3 * three + 2 * two + (union - three - two) == total)
