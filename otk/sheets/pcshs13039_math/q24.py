"""ข้อ 2.9 — the shares leave 5.8% for other sports; 12.2% − 2·5.8% = 0.6% of the pupils is 9, so there are 1500 and football beats
basketball by 8.6% of them: 129.

The answer is the difference. Shares are in tenths of a percent. ``check`` tries each class size."""

from fractions import Fraction

PARAMS = {'shares': (310, 224, 190, 122, 96), 'gap': 9}
ANSWER = 129
VARIANTS = [{'gap': 12}, {'gap': 3}, {'shares': (300, 234, 190, 122, 96)}]
NOTE = 'The badminton share is smudged; read as 9.6%.'


def solve(shares=(310, 224, 190, 122, 96), gap=9):
    other = 1000 - sum(shares)
    n = Fraction(gap * 1000, shares[3] - 2 * other)
    v = n * (shares[0] - shares[1]) / 1000
    return int(v) if v.denominator == 1 else float(v)


def check(shares=(310, 224, 190, 122, 96), gap=9):
    other = 1000 - sum(shares)
    for n in range(1, 10 ** 6):
        cnt = lambda s: Fraction(s * n, 1000)
        if 2 * cnt(other) + gap == cnt(shares[3]) and all(cnt(s).denominator == 1 for s in shares + (other,)):
            return int(cnt(shares[0]) - cnt(shares[1]))
    return None
