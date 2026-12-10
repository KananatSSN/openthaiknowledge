"""ข้อ 8 — in 434 the 4s are worth 400 and 4: 400 − 4 = 396 (option 3).

The answer is the value of the digit in place 10^hi minus the value of the digit in place 10^lo. ``check`` reads the digit string."""

PARAMS = {'n': 434, 'hi': 2, 'lo': 0}
ANSWER = 396
VARIANTS = [{'n': 535}, {'n': 828}, {'n': 717, 'hi': 2, 'lo': 0}]


def solve(n=434, hi=2, lo=0):
    return (n // 10 ** hi % 10) * 10 ** hi - (n // 10 ** lo % 10) * 10 ** lo


def check(n=434, hi=2, lo=0):
    s = str(n)[::-1]
    return int(s[hi] + '0' * hi) - int(s[lo] + '0' * lo)
