"""ข้อ 47 — 0, 10 and 5, 5 have one mean and different distributions. 1 and 2 are what the textbook says of statistics, and 4 falls away to the right.

``check`` compares two sets and the averages of the heights."""
PARAMS = {'always': True}                       # statement 3 says "always the same", or "not always"
ANSWER = '3'
VARIANTS = [{'always': False}]


def solve(always=True):
    return '3' if always else 'ไม่มี'


def check(always=True):
    a, b = (0, 10), (5, 5)
    same_mean, same = sum(a) == sum(b), a == b
    three = (not same_mean or same) == always
    x = [124.5] * 1080 + [154.5] * 690 + [184.5] * 230
    m = sum(x) / 2000
    four = sum((v - m) ** 3 for v in x) > 0     # the tail is on the right
    return ', '.join(str(i) for i, v in enumerate((True, True, three, four), 1) if not v) or 'ไม่มี'
