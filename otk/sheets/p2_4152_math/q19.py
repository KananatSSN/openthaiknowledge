"""ข้อ 19 — Monday (30) and Friday (20) make 50 cakes (option 2).

The pictograph is {day: pictures}, each picture `per` cakes. Each option is a pair of days. The answer is the 1-based option whose two days make `target` cakes. ``check`` counts cakes picture by picture."""

PARAMS = {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 10, 'target': 50, 'opts': [('พุธ', 'พฤหัสบดี'), ('จันทร์', 'ศุกร์'), ('เสาร์', 'อาทิตย์')]}
ANSWER = 2
VARIANTS = [{'target': 90}, {'target': 80}, {'per': 5, 'target': 45}]


def solve(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, target=50, opts=[('พุธ', 'พฤหัสบดี'), ('จันทร์', 'ศุกร์'), ('เสาร์', 'อาทิตย์')]):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if (days[a] + days[b]) * per == target]
    return ok[0] if len(ok) == 1 else None


def check(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, target=50, opts=[('พุธ', 'พฤหัสบดี'), ('จันทร์', 'ศุกร์'), ('เสาร์', 'อาทิตย์')]):
    ok = [i + 1 for i, (a, b) in enumerate(opts) if sum(per for _ in range(days[a])) + sum(per for _ in range(days[b])) == target]
    return ok[0] if len(ok) == 1 else None
