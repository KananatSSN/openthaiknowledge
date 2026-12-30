"""ข้อ 2 — 98 + 97 + 96.

``check`` adds everything; a and b are the numbers in the brackets."""
PARAMS = {'a': 98, 'b': 95}
ANSWER = 291
VARIANTS = [{'a': 98, 'b': 96}]


def solve(a=98, b=95):
    return a * (a + 1) // 2 - b * (b + 1) // 2


def check(a=98, b=95):
    return sum(range(1, a + 1)) - sum(range(1, b + 1))

