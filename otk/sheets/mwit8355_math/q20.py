"""ข้อ 20 — row r, column c holds 2c + 3(r − 1); the block [31 33; 34 36] starts wherever 2c + 3r = 34: (r, c) = (2, 14), (4, 11), (6, 8),
(8, 5), (10, 2), so 5 times.

The answer is the count. ``check`` scans the table for the block.
"""

PARAMS = {"block": ((31, 33), (34, 36))}
ANSWER = 5
VARIANTS = [{"block": ((2, 4), (5, 7))}, {"block": ((101, 103), (104, 106))}, {"block": ((31, 33), (34, 37))}]


def _v(r, c):
    return 2 * c + 3 * (r - 1)


def solve(block=((31, 33), (34, 36))):
    (p, q), (s, t) = block
    if q != p + 2 or s != p + 3 or t != p + 5:
        return 0
    return sum(1 for r in range(1, p + 1) if (p + 3 - 3 * r) % 2 == 0 and (p + 3 - 3 * r) // 2 >= 1)


def check(block=((31, 33), (34, 36))):
    N = max(max(row) for row in block) + 2
    return sum(1 for r in range(1, N) for c in range(1, N)
               if ((_v(r, c), _v(r, c + 1)), (_v(r + 1, c), _v(r + 1, c + 1))) == tuple(map(tuple, block)))
