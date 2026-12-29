"""ข้อ 27 — 0, any, 5, any and an odd digit: 10 · 10 · 5.

``check`` writes every number with five digits."""
PARAMS = {'last': 10000, 'digit': 5}
ANSWER = 500
VARIANTS = [{'last': 20000}, {'last': 5000}]


def solve(last=10000, digit=5):
    return last // 1000 * 10 * 5


def check(last=10000, digit=5):
    return sum(f'{n:05d}'[2] == str(digit) and n % 2 == 1 for n in range(1, last + 1))
