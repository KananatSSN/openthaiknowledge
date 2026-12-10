"""ข้อ 15 — the underlined 9 is the right-hand digit of 99: the ones place, worth 9 (option 1).

The underlined digit is in place 10^k (0 = ones). The answer is (place, value). ``check`` reads the digit string from the left."""

PARAMS = {'n': 99, 'k': 0}
ANSWER = ("หน่วย", 9)
VARIANTS = [{'k': 1}, {'n': 47}, {'n': 35, 'k': 1}]


def solve(n=99, k=0):
    names = ['หน่วย', 'สิบ', 'ร้อย']
    d = n // 10 ** k % 10
    return (names[k], d * 10 ** k)


def check(n=99, k=0):
    s = str(n)
    names = {0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย'}
    return (names[k], int(s[len(s) - 1 - k] + '0' * k))
