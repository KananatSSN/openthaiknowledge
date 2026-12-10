"""ข้อ 15 — 1,000 ml = 1 litre, so the two buckets hold the same (option 3).

The answer is "เท่ากัน" when equal, else the bucket that holds more. ``check`` turns litres into millilitres by adding 1,000 per litre."""

PARAMS = {'ml': 1000, 'litres': 1}
ANSWER = "เท่ากัน"
VARIANTS = [{'ml': 1500}, {'litres': 2}, {'ml': 2000, 'litres': 2}]


def solve(ml=1000, litres=1):
    a, b = ml, litres * 1000
    return 'เท่ากัน' if a == b else ('ถังใบที่ 1' if a > b else 'ถังใบที่ 2')


def check(ml=1000, litres=1):
    b = 0
    for _ in range(litres):
        b += 1000
    return 'เท่ากัน' if ml == b else ('ถังใบที่ 1' if ml > b else 'ถังใบที่ 2')
