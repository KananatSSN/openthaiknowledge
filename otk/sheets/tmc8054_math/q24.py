"""ข้อ 24 — 3⁶ leaves 1 when divided by 7 and 2554 = 6 · 425 + 4, so 3²⁵⁵⁴ leaves 3⁴ → 4: Thursday.

``check`` multiplies step by step; e is the 2554."""
PARAMS = {'e': 2554}
ANSWER = 'พฤหัส'
VARIANTS = [{'e': 2555}]
DAYS = ('อาทิตย์', 'จันทร์', 'อังคาร', 'พุธ', 'พฤหัส', 'ศุกร์', 'เสาร์')


def solve(e=2554):
    return DAYS[(1, 3, 2, 6, 4, 5)[e % 6]]


def check(e=2554):
    r = 1
    for _ in range(e):
        r = 3 * r % 7
    return DAYS[r]

