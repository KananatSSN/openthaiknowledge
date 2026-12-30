"""ข้อ 1 — In the first month 350 people, in the second 400 and in the third 450: the difference is 100.

``check`` takes the people away month by month; second is the 400."""
PARAMS = {'second': 400}
ANSWER = 100
VARIANTS = [{'second': 300}]


def solve(second=400):
    first = 1200 * 7 // 24
    return (1200 - first - second) - first


def check(second=400):
    part = next(k for k in range(1, 1200) if 7 * k + 17 * k == 1200)
    left = 17 * part - second
    return abs(left - 7 * part)

