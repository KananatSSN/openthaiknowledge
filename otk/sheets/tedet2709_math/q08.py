"""ข้อ 8 — d/60 − d/80 = 4 minutes.

``check`` tries the distances; s is the number of minutes late."""
PARAMS = {'s': 2}
ANSWER = 960
VARIANTS = [{'s': 3}]


def solve(s=2):
    return (s + 2) * 60 * 80 // (80 - 60)


def check(s=2):
    for plan in range(1, 200):                # minutes until the line-up
        if 60 * (plan + s) == 80 * (plan - 2):
            return 60 * (plan + s)

