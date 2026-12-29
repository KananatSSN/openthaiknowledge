"""ข้อ 18 — A pass needs 70 in mathematics and 75 in English: ก. and ข. pass, ค. has only 68.

``check`` works out the standard marks."""
PARAMS = {'c': 68}                              # ค.'s mark in mathematics
ANSWER = '5'
VARIANTS = [{'c': 74}]


def solve(c=68):
    return '1' if c >= 58 + 12 else '5'


def check(c=68):
    M = ((70, 75), (72, 75), (c, 79))
    p = tuple((a - 58) / 12 >= 1 and (b - 65) / 10 >= 1 for a, b in M)
    t = ((True, True, True), (False, False, False), (False, True, True), (True, False, True), (True, True, False))
    return str(t.index(p) + 1)
