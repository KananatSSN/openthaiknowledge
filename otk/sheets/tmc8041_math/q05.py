"""ข้อ 5 — 2 = 0010, 0 = 0000, 1 = 0001, 2 = 0010 in base two: three ones.

``check`` divides the number by 2 again and again; the digits are the parameter."""
PARAMS = {'digits': '2012'}
ANSWER = 3
VARIANTS = [{'digits': '2555'}]


def solve(digits='2012'):
    return sum(bin(int(d, 16)).count('1') for d in digits)


def check(digits='2012'):
    n = 0
    for d in digits:
        n = 16 * n + '0123456789ABCDEF'.index(d)
    ones = 0
    while n:
        ones += n % 2
        n //= 2
    return ones
