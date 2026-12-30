"""ข้อ 11 — At D everybody has two blocks to walk. The answer is the option number.

``check`` lets the friends walk step by step; p lists where they stand."""
PARAMS = {'p': ((2, 2), (0, 0), (4, 0))}
ANSWER = 4
VARIANTS = [{'p': ((2, 2), (0, 2), (4, 0))}]


def solve(p=((2, 2), (0, 0), (4, 0))):
    spots = ((1, 1), (2, 1), (3, 1), (2, 0), (3, 0))
    last = [max(abs(x - a) + abs(y - b) for a, b in p) for x, y in spots]
    return last.index(min(last)) + 1 if last.count(min(last)) == 1 else 0


def check(p=((2, 2), (0, 0), (4, 0))):
    spots = ((1, 1), (2, 1), (3, 1), (2, 0), (3, 0))
    zones = [{s} for s in p]
    while True:
        hit = [k for k, s in enumerate(spots, 1) if all(s in z for z in zones)]
        if hit:
            return hit[0] if len(hit) == 1 else 0
        zones = [z | {(x + a, y + b) for x, y in z for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= x + a <= 4 and 0 <= y + b <= 2} for z in zones]

