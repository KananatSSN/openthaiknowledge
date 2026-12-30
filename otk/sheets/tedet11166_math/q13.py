"""ข้อ 13 — 75 minutes at 15 for each box.

``check`` stacks boxes; t is the total."""
PARAMS = {'t': 330}
ANSWER = 5
VARIANTS = [{'t': 345}]


def solve(t=330):
    return (t - 60 - 90 - 45 - 60) // (60 // 4)


def check(t=330):
    boxes = 0
    while 60 + 90 + 45 + 60 + boxes * 15 < t:
        boxes += 1
    return boxes

