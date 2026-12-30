"""ข้อ 2 — 4, 5, 6, 7, 8, 9.

``check`` compares the last four digits; n is the number on the left."""
PARAMS = {'n': 6153495}
ANSWER = 6
VARIANTS = [{'n': 6155495}]


def solve(n=6153495):
    return sum(n < 6150389 + 1000 * d for d in range(10))


def check(n=6153495):
    return len([d for d in '0123456789' if '615' + d + '389' > str(n)])

