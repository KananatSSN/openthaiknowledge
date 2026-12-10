"""ข้อ 7 — Earth's 12,756 km is 652 km more than Venus's 12,104 km, so Earth is larger by 652 km (option 2).

The answer is (the larger body, the difference in kilometres). ``check`` counts up from the smaller diameter."""

PARAMS = {'earth': 12756, 'venus': 12104}
ANSWER = ("โลก", 652)
VARIANTS = [{'venus': 12500}, {'earth': 12000}, {'earth': 6779, 'venus': 12104}]


def solve(earth=12756, venus=12104):
    return ('โลก', earth - venus) if earth > venus else ('ดาวศุกร์', venus - earth)


def check(earth=12756, venus=12104):
    lo, hi = sorted((earth, venus))
    k = 0
    while lo + k < hi:
        k += 1
    return ('โลก' if earth == hi else 'ดาวศุกร์', k)
