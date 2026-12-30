"""ข้อ 16 — 1, 4, 8 and 12 pupils have 200, 190, 180 and 170: together 25.

``check`` lists the pupils; s is the share in percent."""
PARAMS = {'s': 50}
ANSWER = 170
VARIANTS = [{'s': 20}]


def solve(s=50):
    need, total = 50 * s // 100, 0
    for points, n in ((200, 1), (190, 4), (180, 8), (170, 12), (160, 6), (150, 11), (140, 4), (130, 2), (120, 2)):
        total += n
        if total >= need:
            return points


def check(s=50):
    x, y = 9 - 2 - 5, 9 - 1 - 4
    table = {100: {90: 2, 100: 1}, 90: {80: 2, 90: 5, 100: x}, 80: {70: 7, 80: 6, 90: 10, 100: 3}, 70: {60: 1, 70: 4, 80: y}, 60: {60: 2, 70: 1}}
    all_ = sorted((m + e for m, r in table.items() for e, n in r.items() for _ in range(n)), reverse=True)
    return all_[len(all_) * s // 100 - 1] if len(all_) == 50 else None

