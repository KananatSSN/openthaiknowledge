"""ข้อ 16 — the hole is 4 + 6 + 8 + 2 = 20 units, and each brick is 2 units long, so at least 10 bricks (option 2).

The answer is the missing units ÷ brick length. ``check`` lays bricks one at a time."""

PARAMS = {'gaps': [4, 6, 8, 2], 'brick': 2}
ANSWER = 10
VARIANTS = [{'gaps': [4, 6, 8, 4]}, {'brick': 1}, {'gaps': [3, 6, 9], 'brick': 3}]


def solve(gaps=[4, 6, 8, 2], brick=2):
    q, r = divmod(sum(gaps), brick)
    return q if r == 0 else None


def check(gaps=[4, 6, 8, 2], brick=2):
    k = 0
    for g in gaps:
        while g > 0:
            g -= brick
            k += 1
        if g:
            return None
    return k
