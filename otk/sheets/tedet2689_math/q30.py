"""ข้อ 30 — The middle is 21, and the lower right corner is 40 − A.

``check`` tries the numbers; m is the 25 in the bottom row."""
PARAMS = {'m': 25}
ANSWER = 22
VARIANTS = [{'m': 23}]


def solve(m=25):
    # the corners: 40 - A below A, 2 + A opposite it, 21 + m - A beside it; the middle column gives 42 - m above
    return (21 + m + 40 - 42) // 2


def check(m=25):
    for a in range(64):
        x = 63 - 23 - a
        left = 63 - m - x
        top = 63 - 19 - left
        middle = 63 - top - a
        centre = 63 - 19 - 23
        if middle + centre + m == 63 and top + centre + x == 63 and a + centre + left == 63:
            return a
    return None
