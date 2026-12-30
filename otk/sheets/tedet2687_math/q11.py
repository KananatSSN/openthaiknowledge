"""ข้อ 11 — The dot goes round in fours, the ring jumps between two places. The answer is the option number.

``check`` draws picture after picture; n is the number of the picture."""
PARAMS = {'n': 10}
ANSWER = 4
VARIANTS = [{'n': 7}]


def solve(n=10):
    dot = ('top right', 'bottom right', 'bottom left', 'top left')[(n - 1) % 4]
    ring = ('bottom right', 'top left')[(n - 1) % 2]
    o = (('top right', 'bottom left'), ('bottom right', 'bottom right'), ('bottom left', 'bottom right'), ('bottom right', 'top left'))
    return o.index((dot, ring)) + 1


def check(n=10):
    dot, ring = (0, 1), (1, 1)                # row and column
    for _ in range(n - 1):
        dot = (dot[1], 1 - dot[0])            # a quarter turn clockwise
        ring = (1 - ring[0], 1 - ring[1])
    return {((0, 1), (1, 0)): 1, ((1, 1), (1, 1)): 2, ((1, 0), (1, 1)): 3, ((1, 1), (0, 0)): 4}.get((dot, ring))

