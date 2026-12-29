"""ข้อ 16 — 350·450/20² = 393.75, so 394 tiles if cut pieces are reused, as the options intend.

(Without reuse it would take 18·23 = 414, which is not an option.) Lengths in cm.
``check`` lays tile areas down one at a time."""

PARAMS = {'w': 350, 'length': 450, 't': 20}
ANSWER = 394
VARIANTS = [{'t': 30}, {'w': 400, 'length': 600, 't': 25}, {'length': 510}]


def solve(w=350, length=450, t=20):
    return -(-w * length // (t * t))


def check(w=350, length=450, t=20):
    tiles, covered = 0, 0
    while covered < w * length:
        tiles, covered = tiles + 1, covered + t * t
    return tiles
