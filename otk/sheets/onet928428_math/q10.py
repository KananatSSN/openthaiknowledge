"""ข้อ 10 — Halving the segment and then both halves gives 4 equal parts. Half of an obtuse angle is less than 90°, bisecting never gives 3 parts, and 45°–45°–90° is isosceles. The answer is the option number.

``check`` halves a segment and tests the other statements with numbers; parts is the 4."""
PARAMS = {'parts': 4}
ANSWER = 3
VARIANTS = [{'parts': 3}]


def solve(parts=4):
    # n cuts by halving make n + 1 parts, all equal only for a power of 2
    return 3 if parts & (parts - 1) == 0 else 'ไม่มี'


def check(parts=4):
    good = []
    if any(a / 2 > 90 for a in range(91, 180)):
        good.append(1)
    if any(2 ** k % 3 == 0 for k in range(1, 40)):
        good.append(2)
    cuts, pieces = 0, [64]
    while len(pieces) < parts:
        big = max(pieces)
        pieces.remove(big)
        pieces += [big // 2, big // 2]
        cuts += 1
    if cuts == parts - 1 and len(set(pieces)) == 1:
        good.append(3)
    if not any(180 - 2 * a == 90 for a in range(1, 90)):
        good.append(4)
    return good[0] if len(good) == 1 else 'ไม่มี'

