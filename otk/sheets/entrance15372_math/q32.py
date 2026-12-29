"""ข้อ 32 — 2(x − 1) + 2x = 4x − 2, twice an odd number.

``check`` compares the ranges for whole x."""
PARAMS = {'c': 1}                               # g(x) = x − c
ANSWER = '1'
VARIANTS = [{'c': 2}]


def solve(c=1):
    return '1' if c % 2 else '2'


def check(c=1):
    got = {2 * (x - c) + 2 * x for x in range(-100, 101)}
    box = range(-50, 51)
    got = {v for v in got if v in box}
    said = ({v for v in box if v % 2 == 0 and v // 2 % 2 == 1}, {v for v in box if v % 2 == 0 and v // 2 % 2 == 0},
            {v for v in box if v % 2}, {v for v in box if v % 2 == 0})
    return ', '.join(str(i) for i, s in enumerate(said, 1) if s == got)
