"""ข้อ 11 — 3% interest means 3 baht on every 100, so principal : interest = 100 : 3 (option 4).

The answer is (principal, interest) per hundred. ``check`` computes one year's interest on 100."""

PARAMS = {'r': 3}
ANSWER = (100, 3)
VARIANTS = [{'r': 5}, {'r': 2}, {'r': 7}]


def solve(r=3):
    return (100, r)


def check(r=3):
    return (100, int(round(100 * r / 100)))
