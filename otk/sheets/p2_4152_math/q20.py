"""ข้อ 20 — Tuesday has the most pictures (7): 70 cakes (option 1).

The pictograph is {day: pictures}, each picture `per` cakes. The answer is (the day with the most, its cakes). ``check`` compares each day with every other."""

PARAMS = {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 10}
ANSWER = ("อังคาร", 70)
VARIANTS = [{'per': 5}, {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 8}}, {'days': {'จันทร์': 3, 'อังคาร': 1, 'พุธ': 6, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 3}]


def solve(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10):
    top = max(days, key=days.get)
    return (top, days[top] * per) if list(days.values()).count(days[top]) == 1 else None


def check(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10):
    for d, p in days.items():
        if all(p > q for e, q in days.items() if e != d):
            return (d, sum(per for _ in range(p)))
    return None
