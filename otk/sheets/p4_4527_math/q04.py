"""ข้อ 4 — 6 hours = 360 minutes make 360 ÷ 45 = 8 hats (option 3).

The answer is how many whole items fit in the time. ``check`` knits hat after hat."""

PARAMS = {'hours': 6, 'each': 45}
ANSWER = 8
VARIANTS = [{'hours': 9}, {'each': 40}, {'hours': 5, 'each': 25}]


def solve(hours=6, each=45):
    return hours * 60 // each


def check(hours=6, each=45):
    left, k = hours * 60, 0
    while left >= each:
        left -= each
        k += 1
    return k
