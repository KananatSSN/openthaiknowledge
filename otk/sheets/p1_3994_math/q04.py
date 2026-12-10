"""ข้อ 4 — from the 0 mark the clip reaches 3, the pencil 7, the pen 12 and the scissors 13, so longest to shortest is scissors, pen, pencil, clip (option 1).

The answer is the names from longest to shortest. ``check`` picks the longest remaining again and again."""

PARAMS = {'lengths': {'คลิป': 3, 'ดินสอ': 7, 'ปากกา': 12, 'กรรไกร': 13}}
ANSWER = ("กรรไกร", "ปากกา", "ดินสอ", "คลิป")
VARIANTS = [{'lengths': {'คลิป': 3, 'ดินสอ': 14, 'ปากกา': 12, 'กรรไกร': 13}}, {'lengths': {'คลิป': 9, 'ดินสอ': 7, 'ปากกา': 2, 'กรรไกร': 13}}, {'lengths': {'คลิป': 5, 'ดินสอ': 4, 'ปากกา': 3, 'กรรไกร': 2}}]


def solve(lengths={'คลิป': 3, 'ดินสอ': 7, 'ปากกา': 12, 'กรรไกร': 13}):
    return tuple(sorted(lengths, key=lambda k: -lengths[k]))


def check(lengths={'คลิป': 3, 'ดินสอ': 7, 'ปากกา': 12, 'กรรไกร': 13}):
    left, out = dict(lengths), []
    while left:
        k = max(left, key=left.get)
        out.append(k)
        del left[k]
    return tuple(out)
