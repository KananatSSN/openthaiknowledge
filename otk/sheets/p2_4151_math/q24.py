"""ข้อ 24 — 20 cars is 4 pictures: black.

The pictograph is {colour: pictures}, each picture `per` cars. The answer is the colour with exactly `target` cars. ``check`` counts cars picture by picture."""

PARAMS = {'pics': {'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 5, 'target': 20}
ANSWER = "ดำ"
VARIANTS = [{'target': 35}, {'target': 15}, {'per': 4, 'target': 20}]


def solve(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5, target=20):
    hits = [k for k, v in pics.items() if v * per == target]
    return hits[0] if len(hits) == 1 else None


def check(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5, target=20):
    hits = [k for k, v in pics.items() if sum(per for _ in range(v)) == target]
    return hits[0] if len(hits) == 1 else None
