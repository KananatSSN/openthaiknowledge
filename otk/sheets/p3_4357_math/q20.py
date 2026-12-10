"""ข้อ 20 — 4,000 − 2,320 = 1,680 baht for 7 tables: 240 baht each (option 1).

The answer is (have − left) ÷ k. ``check`` tries prices."""

PARAMS = {'have': 4000, 'left': 2320, 'k': 7}
ANSWER = 240
VARIANTS = [{'left': 1900}, {'k': 5}, {'have': 1000, 'left': 370, 'k': 9}]


def solve(have=4000, left=2320, k=7):
    q, r = divmod(have - left, k)
    return q if r == 0 else None


def check(have=4000, left=2320, k=7):
    for p in range(1, have + 1):
        if have - p * k == left:
            return p
    return None
