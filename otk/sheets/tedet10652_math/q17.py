"""ข้อ 17 — The sign is mirrored left to right.

``check`` works with the numbers of the places; f lists the lamps."""
PARAMS = {'f': ('####.', '#....', '###..', '#....', '#....')}
ANSWER = 111
VARIANTS = [{'f': ('####.', '#....', '###..', '#....', '####.')}]


def solve(f=('####.', '#....', '###..', '#....', '#....')):
    turned = [r[::-1] for r in f[::-1]]
    flipped = turned[::-1]
    return sum(5 * y + x + 1 for y, r in enumerate(flipped) for x, c in enumerate(r) if c == '#')


def check(f=('####.', '#....', '###..', '#....', '#....')):
    total = 0
    for n in range(1, 26):
        if ''.join(f)[n - 1] == '#':
            n = 26 - n
            row = (n - 1) // 5
            total += n + 5 * (4 - 2 * row)
    return total

