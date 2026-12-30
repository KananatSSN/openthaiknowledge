"""ข้อ 22 — 9,460,800,000,000 km, so (90 + 0) ÷ 6.

``check`` multiplies in another order and reads the digits; d is the number of days."""
PARAMS = {'d': 365}
ANSWER = 15
VARIANTS = [{'d': 375}]


def solve(d=365):
    n = 300000 * 60 * 60 * 24 * d
    a, _, c, e = (n // 10 ** k % 10 for k in (12, 11, 10, 9))
    return (10 * a + e) // c if n < 10 ** 13 and n % 10 ** 8 == 0 else None


def check(d=365):
    text = f'{24 * d * 3600 * 3:,}00,000'      # the last five zeros are written by hand
    digits = text.replace(',', '')
    assert len(digits) == 13 and digits[5:] == '0' * 8
    return int(digits[0] + digits[3]) / int(digits[2])

