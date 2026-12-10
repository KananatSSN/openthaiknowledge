"""ข้อ 25 — the most (white, 35) and the fewest (red, 15) differ by 20 cars.

The pictograph is {colour: pictures}, each picture `per` cars. The answer is the most cars minus the fewest. ``check`` sorts the counts."""

PARAMS = {'pics': {'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 5}
ANSWER = 20
VARIANTS = [{'per': 4}, {'pics': {'แดง': 1, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}}, {'pics': {'แดง': 6, 'ขาว': 2, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 3}]


def solve(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5):
    return (max(pics.values()) - min(pics.values())) * per


def check(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5):
    c = sorted(sum(per for _ in range(v)) for v in pics.values())
    return c[-1] - c[0]
