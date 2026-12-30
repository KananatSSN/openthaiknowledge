"""ข้อ 9 — Six boxes; one stands behind the pile of two.

``check`` adds the boxes layer by layer; f lists the heights in front and b behind."""
PARAMS = {'f': (1, 2, 0, 0), 'b': (0, 1, 1, 1)}
ANSWER = 36
VARIANTS = [{'f': (1, 2, 0, 0), 'b': (0, 1, 1, 2)}]


def solve(f=(1, 2, 0, 0), b=(0, 1, 1, 1)):
    return 6 * (sum(f) + sum(b))


def check(f=(1, 2, 0, 0), b=(0, 1, 1, 1)):
    n = 0
    for z in range(5):
        n += sum(6 for h in f + b if h > z)
    return n

