"""ข้อ 13 — 4 · 10¹²: 13 digits with the sum 4.

``check`` writes the number out; e is the 7 of 4⁷."""
PARAMS = {'e': 7}
ANSWER = 9
VARIANTS = [{'e': 8}]


def solve(e=7):
    rest = 4 ** (e - 6)
    return 12 + len(str(rest)) - sum(map(int, str(rest)))


def check(e=7):
    s = str(4 ** e * 25 ** 6)
    return len(s) - sum(int(c) for c in s)

