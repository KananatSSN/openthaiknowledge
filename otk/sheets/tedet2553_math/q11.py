"""ข้อ 11 — Z holds 7 and 10, and 6 because Y does.

``check`` tries every set X; f is the last group."""
PARAMS = {'f': (6, 7, 8, 9, 10)}
ANSWER = 23
VARIANTS = [{'f': (6, 7, 8, 9)}]


def solve(f=(6, 7, 8, 9, 10)):
    z = (set(f) - {6, 8, 9}) | ({5, 6, 7, 10} & {4, 6})
    return sum(z)


def check(f=(6, 7, 8, 9, 10)):
    out = set()
    for k in range(2 ** 10):
        x = {i + 1 for i in range(10) if k >> i & 1}
        z = (x | {4, 6}) & {5, 6, 7, 10}
        if z | {6, 8, 9} == set(f):
            out.add(sum(z))
    return out.pop() if len(out) == 1 else None

