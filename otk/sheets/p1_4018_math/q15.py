"""ข้อ 15 — in 47 the underlined 4 is in the tens place, worth 40 (option 1).

The underlined digit is in place 10^k (0 = ones). The answer is (place, value). ``check`` reads the digit string from the left."""

PARAMS = {'n': 47, 'k': 1}
ANSWER = ("สิบ", 40)
VARIANTS = [{'k': 0}, {'n': 83}, {'n': 26, 'k': 0}]


def solve(n=47, k=1):
    names = ['หน่วย', 'สิบ', 'ร้อย']
    d = n // 10 ** k % 10
    return (names[k], d * 10 ** k)


def check(n=47, k=1):
    s = str(n)
    names = {0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย'}
    return (names[k], int(s[len(s) - 1 - k] + '0' * k))
