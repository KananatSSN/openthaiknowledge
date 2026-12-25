"""ข้อ 35 — ending in 0: 5·4·3 = 60; ending in 2 or 8: 2·4·4·3 = 96. Together 156.

``digits`` are the six digits, 0 among them. ``check`` tests every four-digit number."""
PARAMS = {'digits': (0, 1, 2, 3, 7, 8)}
ANSWER = 156
VARIANTS = [{'digits': (0, 1, 2, 3)}, {'digits': (0, 2, 4, 6, 8)}, {'digits': (0, 1, 3, 5, 7, 9)}]


def solve(digits):
    n = len(digits)
    other = sum(d % 2 == 0 for d in digits) - 1
    return (n - 1) * (n - 2) * (n - 3) + other * (n - 2) * (n - 2) * (n - 3)


def check(digits):
    allowed = set(map(str, digits))
    return sum(len(set(str(n))) == 4 and set(str(n)) <= allowed for n in range(1000, 10000, 2))
