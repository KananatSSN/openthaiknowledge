"""ข้อ 20 — 8 baht less the 4-baht sharpener leaves 4 baht (option 2).

Each option is (item, price). The answer is the item whose price leaves `left` baht. ``check`` tries buying each item."""

PARAMS = {'have': 8, 'left': 4, 'opts': [('ยางลบ', 6), ('กบเหลาดินสอ', 4), ('ไม้บรรทัด', 5)]}
ANSWER = "กบเหลาดินสอ"
VARIANTS = [{'left': 2}, {'left': 3}, {'have': 9, 'left': 3}]


def solve(have=8, left=4, opts=[('ยางลบ', 6), ('กบเหลาดินสอ', 4), ('ไม้บรรทัด', 5)]):
    hits = [name for name, p in opts if have - p == left]
    return hits[0] if len(hits) == 1 else None


def check(have=8, left=4, opts=[('ยางลบ', 6), ('กบเหลาดินสอ', 4), ('ไม้บรรทัด', 5)]):
    hits = []
    for name, p in opts:
        money = have
        for _ in range(p):
            money -= 1
        if money == left:
            hits.append(name)
    return hits[0] if len(hits) == 1 else None
