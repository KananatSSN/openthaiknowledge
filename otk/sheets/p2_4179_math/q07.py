"""ข้อ 7 — in 456 the tens digit is worth 50 and the ones digit 6: 50 − 6 = 44 (option 2).

The answer is the value of the digit in place 10^hi minus the value of the digit in place 10^lo. ``check`` reads the digit string."""

PARAMS = {'n': 456, 'hi': 1, 'lo': 0}
ANSWER = 44
VARIANTS = [{'n': 478}, {'n': 391}, {'n': 456, 'hi': 2, 'lo': 1}]


def solve(n=456, hi=1, lo=0):
    return (n // 10 ** hi % 10) * 10 ** hi - (n // 10 ** lo % 10) * 10 ** lo


def check(n=456, hi=1, lo=0):
    s = str(n)[::-1]
    return int(s[hi] + '0' * hi) - int(s[lo] + '0' * lo)
