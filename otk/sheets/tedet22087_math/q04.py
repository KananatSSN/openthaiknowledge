"""ข้อ 4 — 26 ÷ 6 = 4.333…

``check`` divides by hand; n is the 26."""
PARAMS = {'n': 26}
ANSWER = 3
VARIANTS = [{'n': 25}]


def solve(n=26):
    return 100 * n // 6 % 10


def check(n=26):
    rest = n % 6
    for _ in range(2):
        digit, rest = divmod(10 * rest, 6)
    return digit

