"""ข้อ 2 — 84 · 9.

``check`` adds 84 nine times; a is the 21."""
PARAMS = {'a': 21}
ANSWER = 756
VARIANTS = [{'a': 23}]


def solve(a=21):
    return a * 4 * 9


def check(a=21):
    return sum([a + a + a + a] * 9)

