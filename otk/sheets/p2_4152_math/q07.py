"""ข้อ 7 — 1 m and a half is 150 cm, the same as 150 cm, so they stand the same distance away (option 2).

The older child's distance is given in metres (a decimal), the younger's in centimetres. The answer is who stands further, or "เท่ากัน". ``check`` works in centimetres from the start."""

PARAMS = {'m': 1.5, 'cm': 150}
ANSWER = "เท่ากัน"
VARIANTS = [{'cm': 120}, {'m': 2}, {'m': 0.75, 'cm': 80}]


def solve(m=1.5, cm=150):
    from fractions import Fraction
    a = Fraction(str(m)) * 100
    return 'เท่ากัน' if a == cm else ('พี่' if a > cm else 'น้อง')


def check(m=1.5, cm=150):
    a = round(m * 100)
    return 'เท่ากัน' if a == cm else ('พี่' if a > cm else 'น้อง')
