"""ข้อ 2 — 8 and 9.

``check`` compares the written numbers; n is the number on the right."""
PARAMS = {'n': 897999}
ANSWER = 17
VARIANTS = [{'n': 896999}]


def solve(n=897999):
    return sum(d for d in range(10) if 890939 + 1000 * d > n)


def check(n=897999):
    return sum(int(c) for c in '0123456789' if f'89{c}939' > str(n))

