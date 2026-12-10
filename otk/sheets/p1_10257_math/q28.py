"""ข้อ 28 — 11 friends × 3 pencils = 33; with 25 he needs 8 more.

The answer is friends × each − have (0 if enough). ``check`` hands pencils out one friend at a time."""

PARAMS = {'have': 25, 'friends': 11, 'each': 3}
ANSWER = 8
VARIANTS = [{'have': 20}, {'each': 4}, {'have': 10, 'friends': 6, 'each': 2}]


def solve(have=25, friends=11, each=3):
    return max(0, friends * each - have)


def check(have=25, friends=11, each=3):
    short = 0
    left = have
    for _ in range(friends):
        for _ in range(each):
            if left:
                left -= 1
            else:
                short += 1
    return short
