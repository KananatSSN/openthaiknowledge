"""ข้อ 19 — (30 × 24) ÷ 60 = 12 packs (option 3). The answer is the value of that number sentence. ``check`` repacks one pack at a time."""

PARAMS = {'per': 30, 'packs': 24, 'new': 60}
ANSWER = 12
VARIANTS = [{'packs': 30}, {'new': 40}, {'per': 25, 'packs': 12, 'new': 50}]


def solve(per=30, packs=24, new=60):
    q, r = divmod(per * packs, new)
    return q if r == 0 else per * packs / new


def check(per=30, packs=24, new=60):
    left, k = per * packs, 0
    while left >= new:
        left -= new
        k += 1
    return k
