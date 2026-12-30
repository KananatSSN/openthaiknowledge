"""ข้อ 21 — Every 80 minutes. The answer is the option number.

``check`` goes on from the third show; o lists the options."""
PARAMS = {'o': [(16, 30), (17, 0), (17, 30), (17, 40), (18, 0)]}
ANSWER = 3
VARIANTS = [{'o': [(17, 0), (17, 30), (17, 40), (18, 0), (16, 30)]}]


def solve(o=[(16, 30), (17, 0), (17, 30), (17, 40), (18, 0)]):
    return o.index(divmod(11 * 60 + 4 * 80 + 70, 60)) + 1


def check(o=[(16, 30), (17, 0), (17, 30), (17, 40), (18, 0)]):
    h, m = 14, 50
    for _ in range(2):
        # a break of 10 minutes and a show of 70
        m += 10 + 70
        while m >= 60:
            h, m = h + 1, m - 60
    return next(k for k, x in enumerate(o, 1) if x == (h, m))

