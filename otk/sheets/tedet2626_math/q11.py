"""ข้อ 11 — 97 + 48 − 15.

``check`` tries all ways to cut a digit; a is the 397."""
PARAMS = {'a': 397}
ANSWER = 130
VARIANTS = [{'a': 364}]


def solve(a=397):
    cut = lambda v: [int(str(v)[:i] + str(v)[i + 1:]) for i in range(3)]
    return max(cut(a)) + max(cut(428)) - min(cut(165))


def check(a=397):
    two = lambda v: {v // 10, v % 100, v // 100 * 10 + v % 10}
    return max(x + y - z for x in two(a) for y in two(428) for z in two(165))

