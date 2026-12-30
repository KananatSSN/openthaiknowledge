"""ข้อ 10 — (x + 2)² + (y + 1)² = 0 is the single point (−2, −1), none of the four curves.

``check`` looks at the values on a net around the centre; c is the constant 5."""
PARAMS = {'c': 5}
ANSWER = 'จุด'
VARIANTS = [{'c': 1}]


def solve(c=5):
    return 'จุด' if c == 5 else 'วงกลม' if c < 5 else 'เซตว่าง'


def check(c=5):
    v = [(i / 8) ** 2 + (j / 8) ** 2 + 4 * i / 8 + 2 * j / 8 + c for i in range(-80, 81) for j in range(-80, 81)]
    return 'วงกลม' if min(v) < 0 else 'จุด' if min(v) == 0 and v.count(0) == 1 else 'เซตว่าง'
