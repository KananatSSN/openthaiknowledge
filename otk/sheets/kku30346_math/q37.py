"""ข้อ 37 — the same box plots: |median − (max + min)/2| is 5, 6.5, 2 and 4 for 6/1-6/4, so 6/3 (option 3).

The answer is the room. ``solve`` compares the gaps; ``check`` ranks the rooms by the gap scaled to the range.
"""

PARAMS = {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}}
ANSWER = "6/3"
VARIANTS = [{"boxes": {"6/1": (54, 71, 70, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}},
            {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 69, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}},
            {"boxes": {"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 64, 68, 76), "6/4": (60, 74.5, 80, 92, 100)}}]


def solve(boxes={"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}):
    gap = {k: abs(v[2] - (v[0] + v[4]) / 2) for k, v in boxes.items()}
    return min(gap, key=gap.get)


def check(boxes={"6/1": (54, 71, 75, 79, 86), "6/2": (50, 64, 75, 82, 87), "6/3": (40, 52, 60, 68, 76), "6/4": (60, 74.5, 84, 92, 100)}):
    best, room = None, None
    for k, (lo, q1, md, q3, hi) in sorted(boxes.items()):
        g = abs(2 * md - lo - hi)
        if best is None or g < best:
            best, room = g, k
    return room
