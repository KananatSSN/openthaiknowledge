"""ข้อ 10 — โจ้ spent 4 · 590 − 1520 = 840, so the one who spent least, โจ with 360, has most left.

``check`` computes what is left; mean is the 590."""
PARAMS = {'mean': 590}
ANSWER = 'โจ'
VARIANTS = [{'mean': 450}]


def solve(mean=590):
    return 'โจ' if 4 * mean - 1520 > 360 else 'โจ้'


def check(mean=590):
    spent = {'แจ็ค': 480, 'เจน': 680, 'โจ': 360}
    spent['โจ้'] = 4 * mean - sum(spent.values())
    left = {k: 1200 - v for k, v in spent.items()}
    return max(left, key=left.get)
