"""ข้อ 3 — 6 − 3 + 12.

``check`` reads the digits one by one; c is the last number."""
PARAMS = {'c': '1100'}
ANSWER = 15
VARIANTS = [{'c': '1010'}]


def solve(c='1100'):
    return int('110', 2) - int('11', 2) + int(c, 2)


def check(c='1100'):
    def value(s):
        v = 0
        for d in s:
            v = 2 * v + (d == '1')
        return v
    return value('110') - value('11') + value(c)

