"""ข้อ 26 — #18CEFF is rgb(24, 206, 255): a − b + c = 73.

The answer is a − b + c. ``solve`` reads pairs with ``int(…, 16)``; ``check`` reads digit by digit.
"""

PARAMS = {"hexcode": "18CEFF"}
ANSWER = 73
VARIANTS = [{"hexcode": "000000"}, {"hexcode": "FF00FF"}, {"hexcode": "123456"}]


def solve(hexcode="18CEFF"):
    a, b, c = (int(hexcode[i:i + 2], 16) for i in (0, 2, 4))
    return a - b + c


def check(hexcode="18CEFF"):
    digits = "0123456789ABCDEF"
    v = [16 * digits.index(hexcode[i]) + digits.index(hexcode[i + 1]) for i in (0, 2, 4)]
    return v[0] - v[1] + v[2]
