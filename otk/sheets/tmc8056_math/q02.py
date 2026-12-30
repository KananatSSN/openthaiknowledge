"""ข้อ 2 — 2554 · 2²⁰¹¹ = 1277 · 2²⁰¹²: n = 2011, k = 2554 gives 4565 and n = 2012, k = 1277 gives 3289. Both are options.

``check`` tests every n; terms is the 2554."""
PARAMS = {'terms': 2554}
ANSWER = '3289, 4565'
VARIANTS = [{'terms': 2555}]


def solve(terms=2554):
    sums, n, k = [], 2011, terms
    while True:
        sums.append(n + k)
        if k % 2:
            break
        n, k = n + 1, k // 2
    return ', '.join(str(v) for v in (3288, 3289, 3831, 4565) if v in sums) or 'ไม่มี'


def check(terms=2554):
    total = sum(2 ** 2011 for _ in range(terms))
    sums = {n + total // 2 ** n for n in range(1, 2030) if total % 2 ** n == 0}
    return ', '.join(str(v) for v in (3288, 3289, 3831, 4565) if v in sums) or 'ไม่มี'
