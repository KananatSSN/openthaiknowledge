"""ข้อ 2 — the truth is Y ≤ N + 1, Y ≥ 6, J > N and N + Y + J ≤ 18, so N ≤ 5: ณเดชน์ has the fewest.

``total`` is the 18. ``check`` lists all results up to 12 marks each."""
PARAMS = {'total': 18}
ANSWER = 'ณเดชน์'
VARIANTS = [{'total': 17}, {'total': 19}, {'total': 25}]


def solve(total):
    # with N = 6 ญาญ่า can also have 6, and that takes 6 + 6 + 7 marks
    return 'ณเดชน์' if total < 19 else 'ข้อมูลไม่เพียงพอ'


def check(total):
    seen = set()
    for n in range(13):
        for y in range(13):
            for j in range(13):
                if not y >= n + 2 and not y <= 5 and not j <= n and not n + y + j > total:
                    low = min(n, y, j)
                    seen.add(tuple(name for name, v in (('ณเดชน์', n), ('ญาญ่า', y), ('เจเจ', j)) if v == low))
    if len(seen) == 1:
        return 'และ'.join(seen.pop())
    return 'ข้อมูลไม่เพียงพอ'
