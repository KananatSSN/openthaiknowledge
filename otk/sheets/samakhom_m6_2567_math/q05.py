"""ข้อ 5 — P′(1) = 9·10⁸·1,111,111,111 = 9,999,999,999·10⁸: 18 digits with the sum 90, together 108.

``m`` is the last power of ten and ``e`` the outer power, both 9. ``check`` carries the derivative along while multiplying."""
PARAMS = {'m': 9, 'e': 9}
ANSWER = 108
VARIANTS = [{'m': 2, 'e': 3}, {'e': 2}, {'m': 4, 'e': 7}]


def solve(m, e):
    value = e * (m + 1) ** (e - 1) * ((10 ** (m + 1) - 1) // 9)
    return len(str(value)) + sum(map(int, str(value)))


def check(m, e):
    base, slope = 0, 0
    for k in range(m + 1):
        base, slope = base + 1, slope + 10 ** k           # the value and derivative at 1
    a, b = 1, 0
    for _ in range(e):
        a, b = a * base, a * slope + b * base
    digits = []
    while b:
        b, d = divmod(b, 10)
        digits.append(d)
    return len(digits) + sum(digits)
