"""ข้อ 6 — the underlined 7 is the last digit of 777: the ones place, worth 7 (option 1).

The underlined digit is given by its position from the right (0 = ones). The answer is (place, value). ``check`` reads the digit string from the left."""

PARAMS = {'n': 777, 'k': 0}
ANSWER = ("หน่วย", 7)
VARIANTS = [{'k': 1}, {'k': 2}, {'n': 365, 'k': 1}]


def solve(n=777, k=0):
    names = ['หน่วย', 'สิบ', 'ร้อย']
    d = n // 10 ** k % 10
    return (names[k], d * 10 ** k)


def check(n=777, k=0):
    s = str(n)
    i = len(s) - 1 - k
    names = {0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย'}
    return (names[k], int(s[i] + '0' * k))
