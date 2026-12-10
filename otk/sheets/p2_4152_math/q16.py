"""ข้อ 16 — 40 cakes is 4 pictures: Wednesday (option 2).

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the day with exactly `target` cakes. ``check`` counts cakes picture by picture."""

PARAMS = {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 10, 'target': 40}
ANSWER = "พุธ"
VARIANTS = [{'target': 70}, {'target': 20}, {'per': 5, 'target': 35}]


def solve(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, target=40):
    hits = [d for d, p in days.items() if p * per == target]
    return hits[0] if len(hits) == 1 else None


def check(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, target=40):
    hits = [d for d, p in days.items() if sum(per for _ in range(p)) == target]
    return hits[0] if len(hits) == 1 else None
