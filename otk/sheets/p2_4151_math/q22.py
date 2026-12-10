"""ข้อ 22 — white has the most pictures, 7 × 5 = 35 cars.

The pictograph is {colour: pictures}, each picture `per` cars. The answer is (the colour with the most, its cars). ``check`` counts cars picture by picture and compares each colour with every other."""

PARAMS = {'pics': {'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 5}
ANSWER = ("ขาว", 35)
VARIANTS = [{'per': 4}, {'pics': {'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 8, 'ดำ': 4}}, {'pics': {'แดง': 9, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 3}]


def solve(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5):
    top = max(pics, key=pics.get)
    return (top, pics[top] * per) if list(pics.values()).count(pics[top]) == 1 else None


def check(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5):
    cars = {k: sum(per for _ in range(v)) for k, v in pics.items()}
    for k in cars:
        if all(cars[k] > cars[j] for j in cars if j != k):
            return (k, cars[k])
    return None
