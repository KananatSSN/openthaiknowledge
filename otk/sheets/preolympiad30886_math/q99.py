"""ข้อ 99 — ∠B = (180 − 116)/2 = 32°, and the exterior angle ACD = 40 + 32 = 72°.

``check`` goes round the quadrilateral-free way: ∠ACB first, then its supplement."""

PARAMS = {'cab': 40, 'bed': 116}
ANSWER = 72
VARIANTS = [{'cab': 50}, {'bed': 100}, {'cab': 35, 'bed': 124}]


def solve(cab=40, bed=116):
    return cab + (180 - bed) / 2


def check(cab=40, bed=116):
    b = next(b for b in range(1, 90) if b + b + bed == 180)
    acb = 180 - cab - b
    return 180 - acb
