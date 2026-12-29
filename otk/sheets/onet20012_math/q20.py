"""ข้อ 20 — The boxes are 15 − 11 = 4 and 17 − 14 = 3 long, so option 5 holds; the other values are misread.

``first`` and ``second`` are (least, Q₁, median, Q₃, greatest). The answer lists the correct options.
``check`` strikes out the wrong ones."""

PARAMS = {'first': (9, 11, 13, 15, 16), 'second': (13, 14, 15, 17, 18)}
ANSWER = '5'
VARIANTS = [{'first': (9, 12, 13, 14, 16)}, {'second': (13, 14, 15, 16, 16)}, {'first': (9, 11, 12.5, 14, 16)}]


def solve(first=(9, 11, 13, 15, 16), second=(13, 14, 15, 17, 18)):
    true = (second[4] - second[0] == 3, first[2] == 12.5, first[1] == 12, second[3] == 16,
            first[3] - first[1] > second[3] - second[1])
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t) or 'ไม่มี'


def check(first=(9, 11, 13, 15, 16), second=(13, 14, 15, 17, 18)):
    left = {1, 2, 3, 4, 5}
    if second[0] + 3 != second[4]:
        left.remove(1)
    if 2 * first[2] != 25:
        left.remove(2)
    if first.index(first[1]) != 1 or first[1] - 12:
        left.remove(3)
    if second[3] - 16:
        left.remove(4)
    if first[3] + second[1] <= second[3] + first[1]:
        left.remove(5)
    return ', '.join(map(str, sorted(left))) or 'ไม่มี'
