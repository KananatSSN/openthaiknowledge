"""ข้อ 19 — Wednesday has 30 %, 180 sticks with 3 baht profit: 540.

``check`` takes the other days away; n is the 600."""
PARAMS = {'n': 600}
ANSWER = 540
VARIANTS = [{'n': 800}]


def solve(n=600):
    return n * 30 // 100 * 3


def check(n=600):
    wed = n - sum(n * p // 100 for p in (15, 10, 25, 20))
    return wed * 10 - wed * 7

