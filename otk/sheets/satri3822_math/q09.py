"""ข้อ 9 — n pencils cost 104 and n − 1 cost 91: each is 13 baht and he wanted 8 (option 1).

The answer is (price, number). ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'money': 100, 'short': 4, 'left': 9}
ANSWER = (13, 8)
VARIANTS = [{'short': 10}, {'left': 2}, {'money': 120, 'short': 6, 'left': 6}]


def solve(money=100, short=4, left=9):
    p = short + left
    v = Fraction(money + short, p)
    return (p, int(v)) if v.denominator == 1 else None


def check(money=100, short=4, left=9):
    for p in range(1, 200):
        for n in range(1, 200):
            if n * p == money + short and (n - 1) * p == money - left:
                return (p, n)
    return None
