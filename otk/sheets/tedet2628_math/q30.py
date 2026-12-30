"""ข้อ 30 — 4⁴.

``check`` cuts the field; n is the 4 cuts."""
PARAMS = {'n': 4}
ANSWER = 256
VARIANTS = [{'n': 3}]


def solve(n=4):
    return 4 ** n


def check(n=4):
    fields = 1
    for _ in range(n):
        fields += 3 * fields                     # each field becomes four
    return fields
